#!/usr/bin/env bash
# Model an unmapped host render GID without claiming a real GPU encode pass.
set -euo pipefail
image="${OPENSAGETV_VIBE_SERVER_IMAGE:-ghcr.io/opensagetv-vibe/opensagetv-vibe-server:u26-gpu-j11-stock}"
name="opensagetv-vibe-stock-gpu-group-$(date +%s)-$$"
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
mkdir -p "$root/artifacts/active/STOCK-005"
log="$root/artifacts/active/STOCK-005/$name.log"
cleanup() { docker logs "$name" > "$log" 2>&1 || true; docker rm -f -v "$name" >/dev/null 2>&1 || true; }
trap cleanup EXIT
docker run -d --name "$name" --network none --entrypoint /usr/bin/tini -e JAVA_MEM_MB=512 "$image" \
  -- bash -euc '
    mkdir -p /dev/dri
    mknod /dev/dri/renderD128 c 1 3
    chown 0:65432 /dev/dri/renderD128
    exec /usr/local/bin/sagetv-stock-entrypoint
  ' >/dev/null
for _ in $(seq 1 90); do
  if [[ "$(docker inspect "$name" --format '{{.State.Health.Status}}')" == healthy ]]; then break; fi
  [[ "$(docker inspect "$name" --format '{{.State.Running}}')" == true ]] || { docker logs "$name" >&2; exit 1; }
  sleep 1
done
[[ "$(docker inspect "$name" --format '{{.State.Health.Status}}')" == healthy ]]
docker exec "$name" bash -euc 'getent group 65432; id -G sagetv | tr " " "\n" | grep -qx 65432; pid=$(cat /tmp/sagetv.pid); grep "^Groups:" "/proc/$pid/status" | grep -qw 65432; test "$(stat -c %u /proc/$pid)" = 99; cd "$SAGETV_HOME"; sha256sum --quiet --check /usr/local/share/sagetv-stock/protected.sha256'
echo 'PASS: unknown mapped GPU GID creates a supplementary group and stock starts non-root; not a GPU transcode claim'
