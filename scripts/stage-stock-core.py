#!/usr/bin/env python3
"""Stage a pinned official binary release without rebuilding or patching Core."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]

def no_link_ancestors(path: Path) -> None:
    for candidate in (path, *path.parents):
        if candidate.is_symlink() or getattr(candidate, 'is_junction', lambda: False)():
            raise ValueError('Stock stage path traverses a link/reparse point')

def sha256(path: Path) -> str:
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def members_checked(archive: tarfile.TarFile) -> list[tarfile.TarInfo]:
    members = archive.getmembers()
    seen = set()
    total = 0
    for item in members:
        path = PurePosixPath(item.name)
        if (path.is_absolute() or '..' in path.parts or '\\' in item.name
                or not path.parts or ':' in path.parts[0] or item.name in seen
                or not (item.isfile() or item.isdir())):
            raise ValueError(f'Unsafe or duplicate release member: {item.name}')
        seen.add(item.name)
        total += item.size
    if len(members) > 20000 or total > 1024 * 1024 * 1024:
        raise ValueError('Official archive exceeds bounded release size')
    return members

def stage(archive_path: Path, output: Path, pin: dict) -> None:
    no_link_ancestors(output)
    if sha256(archive_path) != pin['archive_sha256']:
        raise ValueError('Official archive SHA256 mismatch')
    with tarfile.open(archive_path, 'r:gz') as archive:
        members = members_checked(archive)
        jar = archive.extractfile('Sage.jar')
        if jar is None or hashlib.sha256(jar.read()).hexdigest() != pin['sage_jar_sha256']:
            raise ValueError('Official Sage.jar SHA256 mismatch')
        if output.exists():
            raise ValueError('Stock stage exists; verify/reuse or retire it explicitly')
        output.parent.mkdir(parents=True, exist_ok=True)
        output.mkdir()
        # This newly owned build-input directory never names appdata. On error
        # leave it visible for diagnosis rather than recursively deleting paths.
        server = output/'server'
        server.mkdir()
        archive.extractall(server, members=members, filter='data')
        hashes = {p.relative_to(server).as_posix(): sha256(p)
                  for p in sorted(server.rglob('*')) if p.is_file()}
        (output/'stock-release.json').write_text(json.dumps(
            dict(pin, files=hashes), indent=2, sort_keys=True)+'\n', encoding='utf-8')
        protected = {name: digest for name, digest in hashes.items()
                     if name in {'Sage.jar', 'ffmpeg'} or name.endswith('.so')}
        (output/'protected.sha256').write_text(''.join(
            f'{digest}  {name}\n' for name, digest in sorted(protected.items())), encoding='ascii')

def verify(output: Path, pin: dict) -> None:
    no_link_ancestors(output)
    if output.is_symlink():
        raise ValueError('Stock stage must not be a symlink')
    saved = json.loads((output/'stock-release.json').read_text(encoding='utf-8'))
    if any(saved.get(k) != v for k, v in pin.items()):
        raise ValueError('Stage does not match pinned official release')
    actual = {}
    for p in (output/'server').rglob('*'):
        if p.is_symlink():
            raise ValueError('Stock stage contains a symlink')
        if p.is_file():
            actual[p.relative_to(output/'server').as_posix()] = sha256(p)
    if actual != saved['files'] or actual.get('Sage.jar') != pin['sage_jar_sha256']:
        raise ValueError('Stock stage byte inventory changed')
    expected = ''.join(f'{digest}  {name}\n' for name, digest in sorted(actual.items())
                       if name in {'Sage.jar', 'ffmpeg'} or name.endswith('.so'))
    if (output/'protected.sha256').read_text(encoding='ascii') != expected:
        raise ValueError('Protected Core inventory changed')

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    parser.add_argument('--verify-only', action='store_true')
    args = parser.parse_args()
    pin = json.loads((ROOT/'config/stock-core.json').read_text(encoding='utf-8'))
    output = ROOT/'artifacts/stock'
    if output.exists():
        verify(output, pin)
    elif args.verify_only:
        raise ValueError('Stock build inputs have not been staged')
    elif args.archive:
        stage(args.archive.resolve(), output, pin)
    else:
        with tempfile.TemporaryDirectory(prefix='sagetv-stock-release-') as tmp:
            download = Path(tmp)/'official.tar.gz'
            subprocess.run(['curl','--fail','--location','--silent','--show-error',
                            '--output',str(download),pin['url']], check=True)
            stage(download, output, pin)
    verify(output, pin)
    print(f"PASS: untouched official stock {pin['version']} JAR/native inventory")

if __name__ == '__main__':
    main()
