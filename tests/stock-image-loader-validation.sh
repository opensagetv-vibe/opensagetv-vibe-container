#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
image="${OPENSAGETV_VIBE_SERVER_IMAGE:-ghcr.io/opensagetv-vibe/opensagetv-vibe-server:u26-gpu-j11-stock}"
probe_dir="$(mktemp -d)"
containers=()
cleanup() {
  for container in "${containers[@]}"; do docker rm -f -v "$container" >/dev/null 2>&1 || true; done
  rm -f -- "$probe_dir/probe"; rmdir -- "$probe_dir"
}
trap cleanup EXIT
gcc -o "$probe_dir/probe" "$root/tests/stock-image-loader-probe.c" -ldl
library=/usr/local/share/sagetv-dist/libImageLoader.so
png=/usr/local/share/sagetv-dist/STVs/SageTV7/Themes/Standard/BlackBGFillSquare.png
# The negative case catches the previously documented ABI collision. A null
# result or contained diagnostic-process abort is failure, never a server test.
negative_container="$(docker create --network none --entrypoint /stock-probe \
  -e LD_LIBRARY_PATH=/usr/local/share/sagetv-dist "$image" "$library" "$png")"
containers+=("$negative_container")
docker cp "$probe_dir/probe" "$negative_container:/stock-probe"
set +e
docker start -a "$negative_container"
negative=$?
set -e
[[ "$negative" != 0 ]] || { echo 'Expected stock/global-PNG collision was not reproduced' >&2; exit 1; }
[[ "$negative" == 6 || "$negative" == 134 ]] || { echo "Unexpected diagnostic failure: $negative" >&2; exit 1; }
positive_container="$(docker create --network none --entrypoint /stock-probe \
  -e LD_LIBRARY_PATH=/usr/local/share/sagetv-dist -e "LD_PRELOAD=$library" \
  "$image" "$library" "$png")"
containers+=("$positive_container")
docker cp "$probe_dir/probe" "$positive_container:/stock-probe"
docker start -a "$positive_container"
docker run --rm --network none --entrypoint bash "$image" -euc \
  'cd /usr/local/share/sagetv-dist; sha256sum --quiet --check /usr/local/share/sagetv-stock/protected.sha256'
echo 'PASS: PNG loader-order workaround, original Core/native/FFmpeg bytes unchanged'
