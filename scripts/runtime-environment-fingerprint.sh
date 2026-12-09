#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
if [[ "${SAGETV_CORE_FLAVOR:-stock}" == stock ]]; then
  (cd "$root"; find modern/Stock.Dockerfile modern/stock-rootfs \
    modern/rootfs/usr/local/bin/gpu-check modern/rootfs/usr/local/bin/sagetv-supervisor \
    config/stock-core.json scripts/stage-stock-core.py -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum) \
    | sha256sum | cut -d' ' -f1
  exit 0
fi
(
  cd "$root"
  find modern/Dockerfile modern/rootfs resources artifacts/core-mcp -type f -print0 \
    | LC_ALL=C sort -z \
    | xargs -0 sha256sum
) | sha256sum | cut -d' ' -f1
