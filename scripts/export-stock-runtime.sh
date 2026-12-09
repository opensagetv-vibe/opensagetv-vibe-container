#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
metadata_only=false
case "${1:-}" in '') ;; --metadata-only) metadata_only=true ;; *) echo 'Usage: export-stock-runtime.sh [--metadata-only]' >&2; exit 2 ;; esac
output="$root/output/releases/stock-9.2.17-u26/images"
mkdir -p "$output"
release_dir="$(dirname "$output")"
sbom_script="${STOCK_SBOM_SCRIPT:-$root/../opensagetv-vibe-build-env/scripts/generate-sbom.py}"
[[ -f "$sbom_script" ]] || { echo 'Unified SPDX generator required; use the build-environment release command' >&2; exit 2; }
mkdir -p "$release_dir/sbom"
production="${OPENSAGETV_VIBE_SERVER_IMAGE:-ghcr.io/opensagetv-vibe/opensagetv-vibe-server:u26-gpu-j11-stock}"
debug="${OPENSAGETV_VIBE_SERVER_DEBUG_IMAGE:-ghcr.io/opensagetv-vibe/opensagetv-vibe-server:u26-gpu-j11-stock-debug}"
expected="$(SAGETV_CORE_FLAVOR=stock bash "$root/scripts/runtime-environment-fingerprint.sh")"
for image in "$production" "$debug"; do
  [[ "$(docker image inspect "$image" --format '{{index .Config.Labels "org.opensagetv.vibe.core.flavor"}}')" == stock ]] || {
    echo 'Refusing stock export of non-stock image' >&2; exit 2;
  }
  [[ "$(docker image inspect "$image" --format '{{index .Config.Labels "org.opensagetv.vibe.runtime-environment.fingerprint"}}')" == "$expected" ]] || {
    echo 'Stock image does not match current runtime inputs; build and qualify it first' >&2; exit 2;
  }
  suffix=''; kind=production; [[ "$image" != "$debug" ]] || { suffix='-debug'; kind=debug; }
  image_id="$(docker image inspect "$image" --format '{{.Id}}')"
  docker run --rm --entrypoint /usr/bin/dpkg-query "$image" -W \
    '-f=${Package}\t${Version}\t${Architecture}\n' | LC_ALL=C sort > "$release_dir/sbom/$kind-packages.tsv"
  python3 "$sbom_script" --name "sagetv-stock-$kind" --version 9.2.17-u26 \
    --image-id "$image_id" --packages "$release_dir/sbom/$kind-packages.tsv" \
    --output "$release_dir/sbom/$kind-image.spdx.json"
  if [[ "$metadata_only" != true ]]; then
    target="$output/sagetv-stock-u26-gpu-j11$suffix.tar.gz"
    docker save "$image" | gzip > "$target"
    gzip -t "$target"
    (cd "$output"; sha256sum "$(basename "$target")" > "$(basename "$target").sha256")
  fi
done
cp "$root/unRAID/opensagetv-vibe/sagetv-stock-u26-gpu-j11.xml" "$(dirname "$output")/"
cp "$root/config/stock-core.json" "$(dirname "$output")/"
cp "$root/README.md" "$root/LICENSE" "$release_dir/"
python3 - "$root" "$release_dir" "$production" "$debug" "$metadata_only" <<'PY'
import json,pathlib,subprocess,sys
root,output,production,debug,metadata_only=sys.argv[1:]
git=['git','-c',f'safe.directory={root}','-C',root]
images={}
for kind,tag in [('production',production),('debug',debug)]:
    image=json.loads(subprocess.check_output(['docker','image','inspect',tag]))[0]
    images[kind]={'tag':tag,'id':image['Id'],'labels':image['Config']['Labels']}
data={'format':'sagetv-stock-runtime-v1','metadata_only':metadata_only=='true',
      'source_revision':subprocess.check_output(git+['rev-parse','HEAD'],text=True).strip(),
      'working_tree_dirty':bool(subprocess.check_output(git+['status','--porcelain'],text=True).strip()),
      'official_core':json.loads((pathlib.Path(root)/'config/stock-core.json').read_text()),
      'plugin_policy':'SageTV plugin manager only; no image-seeded add-ons',
      'images':images}
for kind in images:
    sbom=json.loads((pathlib.Path(output)/f'sbom/{kind}-image.spdx.json').read_text())
    assert sbom['spdxVersion']=='SPDX-2.3' and len(sbom['packages'])>1
(pathlib.Path(output)/'release-manifest.json').write_text(json.dumps(data,indent=2)+'\n')
PY
(cd "$release_dir"; find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS; sha256sum -c SHA256SUMS >/dev/null)
if [[ "$metadata_only" == true ]]; then
  echo "Stock metadata only (no image archives exported): $release_dir"
else
  echo "Stock runtime exports: $release_dir"
fi
