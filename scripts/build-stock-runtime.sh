#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 "$root/scripts/stage-stock-core.py"
fingerprint="$(bash "$root/scripts/runtime-environment-fingerprint.sh")"
production="${OPENSAGETV_VIBE_SERVER_IMAGE:-ghcr.io/opensagetv-vibe/opensagetv-vibe-server:u26-gpu-j11-stock}"
debug="${OPENSAGETV_VIBE_SERVER_DEBUG_IMAGE:-ghcr.io/opensagetv-vibe/opensagetv-vibe-server:u26-gpu-j11-stock-debug}"
for image in "$production" "$debug"; do
  old_flavor="$(docker image inspect "$image" --format '{{index .Config.Labels "org.opensagetv.vibe.core.flavor"}}' 2>/dev/null || true)"
  [[ -z "$old_flavor" || "$old_flavor" == stock ]] || { echo 'Refusing to replace non-stock image tag' >&2; exit 2; }
  [[ "$image" != *:u26-gpu-j11 && "$image" != *:u26-gpu-j11-debug ]] || {
    echo 'Stock runtime requires separate stock image tags' >&2; exit 2;
  }
done
revision="$(git -c safe.directory="$root" -C "$root" rev-parse HEAD)"
for target in production debug; do
  image="$production"; [[ "$target" != debug ]] || image="$debug"
  installed="$(docker image inspect "$image" --format '{{index .Config.Labels "org.opensagetv.vibe.runtime-environment.fingerprint"}}' 2>/dev/null || true)"
  if [[ "$installed" == "$fingerprint" && "${FORCE_RUNTIME_IMAGE_BUILD:-false}" != true ]]; then
    echo "Stock runtime unchanged: $image"; continue
  fi
  docker buildx build --load --platform linux/amd64 --target "$target" \
    --build-arg "SOURCE_REVISION=$revision" \
    --build-arg "RUNTIME_ENVIRONMENT_FINGERPRINT=$fingerprint" \
    -f "$root/modern/Stock.Dockerfile" -t "$image" "$root"
done
