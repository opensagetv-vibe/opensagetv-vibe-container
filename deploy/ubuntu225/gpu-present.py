#!/usr/bin/python3
"""Read PCI display hardware only: never load modules or run vendor probes."""
import argparse
from pathlib import Path
import sys

VENDORS={'nvidia':'0x10de','amd':'0x1002','intel':'0x8086'}


def present(vendor,root=Path('/sys/bus/pci/devices')):
    expected=VENDORS[vendor]
    for device in root.iterdir():
        try:
            if ((device/'vendor').read_text().strip().lower()==expected
                    and int((device/'class').read_text().strip(),16)>>16==3):
                return True
        except (FileNotFoundError,PermissionError,ValueError):
            continue
    return False


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--vendor',choices=tuple(VENDORS),required=True)
    args=parser.parse_args()
    # Use77, not1: nvidia-powerd's SuccessExitStatus=1 treats1 as success
    # even in ExecCondition.77 skips the service without a failed unit.
    try:
        available=present(args.vendor)
    except OSError:
        # Never fail open through powerd's SuccessExitStatus=1 if sysfs
        # cannot be inspected. Preserve the driver and skip this activation.
        print('GPU PCI presence unavailable; skipping vendor service.',file=sys.stderr)
        return 77
    return 0 if available else 77


if __name__=='__main__':raise SystemExit(main())
