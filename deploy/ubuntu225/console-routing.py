#!/usr/bin/python3
"""Host225 console routing only; no DRM modesetting or SageTV changes."""
import array
import json
from pathlib import Path
import time


def identify(root=Path('/sys/class/graphics')):
    found = {}
    for fb in root.glob('fb[0-9]*'):
        device = fb / 'device'
        try:
            vendor = (device / 'vendor').read_text().strip()
            chip = (device / 'device').read_text().strip()
            driver = (fb / 'name').read_text().strip()
        except FileNotFoundError:
            continue  # Firmware/simple framebuffers have no PCI identity.
        if vendor == '0x1002' and chip == '0x7340' and driver == 'amdgpudrmfb':
            key = 'rx5500'
        elif vendor == '0x1002' and chip == '0x9616' and driver == 'radeondrmfb':
            key = 'onboard'
        else:
            continue
        if key in found:
            raise RuntimeError('Ambiguous framebuffer: ' + key)
        found[key] = int(fb.name[2:])
    return found


def assignments(devices):
    if 'rx5500' in devices:
        return [(1,'rx5500')]+([(2,'onboard')] if 'onboard' in devices else [])
    if 'onboard' in devices:return [(1,'onboard')]
    return []  # Another card/firmware framebuffer keeps its kernel defaults.


def main():
    import fcntl  # Linux runtime only; identity checks remain host-testable.
    deadline = time.monotonic() + 30
    while True:
        try:
            devices = identify()
            if devices:break
        except (OSError, RuntimeError):
            if time.monotonic() >= deadline:
                raise
            time.sleep(1)
        if time.monotonic() >= deadline:
            print(json.dumps({'skipped':True,'reason':'No optional identified AMD framebuffer; preserving kernel console'}))
            return
        time.sleep(1)
    # One virtual terminal has one framebuffer, not a cross-GPU mirror.
    # tty1 is the user's confirmed RX5500 console; tty2 remains onboard.
    result = []
    selected=assignments(devices)
    with open('/dev/fb' + str(devices[selected[0][1]]), 'r+b', buffering=0) as fb:
        for tty, name in selected:
            mapping = array.array('I', [tty, 0])
            fcntl.ioctl(fb.fileno(), 0x460f, mapping, True)
            before = mapping[1]
            mapping[1] = devices[name]
            if before != mapping[1]:
                fcntl.ioctl(fb.fileno(), 0x4610, mapping, True)
            fcntl.ioctl(fb.fileno(), 0x460f, mapping, True)
            if mapping[1] != devices[name]:
                raise RuntimeError('Console mapping readback failed')
            result.append(dict(tty=tty, gpu=name, framebuffer=mapping[1], before=before))
    print(json.dumps(dict(mappings=result, mirrored=False)))


if __name__ == '__main__':
    main()
