#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
image="${OPENSAGETV_VIBE_SERVER_IMAGE:-ghcr.io/opensagetv-vibe/opensagetv-vibe-server:u26-gpu-j11-stock}"
[[ "$(docker image inspect "$image" --format '{{index .Config.Labels "org.opensagetv.vibe.core.flavor"}}')" == stock ]] || exit 2
suffix="$(date +%s)-$$"
name="opensagetv-vibe-stock-test-$suffix"
network="$name-net"; volume="$name-data"
dev_id="$(hostname)"; attached=false
result_dir="$root/artifacts/active/STOCK-003"
mkdir -p "$result_dir"
log="$result_dir/runtime-$suffix.log"
cleanup() {
  docker logs "$name" > "$log" 2>&1 || true
  docker rm -f -v "$name" >/dev/null 2>&1 || true
  if [[ "$attached" == true ]]; then docker network disconnect -f "$network" "$dev_id" >/dev/null 2>&1 || true; fi
  docker network rm "$network" >/dev/null 2>&1 || true
  docker volume rm "$volume" >/dev/null 2>&1 || true
}
trap cleanup EXIT
docker network create --label org.opensagetv.vibe.test=stock-runtime "$network" >/dev/null
docker volume create --label org.opensagetv.vibe.test=stock-runtime "$volume" >/dev/null
docker network connect "$network" "$dev_id"; attached=true
docker run -d --name "$name" --network "$network" \
  --label org.opensagetv.vibe.test=stock-runtime -e PUID=99 -e PGID=100 -e JAVA_MEM_MB=512 \
  --mount "type=volume,source=$volume,target=/opt/sagetv" "$image" >/dev/null
ready=false
for _ in $(seq 1 120); do
  if [[ "$(docker inspect "$name" --format '{{.State.Health.Status}}')" == healthy ]]; then ready=true; break; fi
  [[ "$(docker inspect "$name" --format '{{.State.Running}}')" == true ]] || break
  sleep 1
done
[[ "$ready" == true ]] || { docker logs "$name" >&2; echo 'Stock startup failed' >&2; exit 1; }
docker exec "$name" bash -euc 'command -v ifconfig; ifconfig -a >/dev/null'
docker exec "$name" bash -euc 'cd "$SAGETV_HOME"; sha256sum --check /usr/local/share/sagetv-stock/protected.sha256; ./ffmpeg -version >/dev/null'
docker exec "$name" bash -euc 'test "$(stat -c %u /proc/$(cat /tmp/sagetv.pid))" = 99'
docker exec "$name" bash -euc 'test ! -d /usr/local/share/sagetv-options; ! grep -E "^epg/epg_import_plugin=xmltv|^vibe/core_mcp|^sagetv_core_plugins/opensagetvvibe" "$SAGETV_HOME/Sage.properties"'
python3 - "$name" <<'PY'
import socket,sys
host=sys.argv[1]
for port in (42024,7818,31099):
    with socket.create_connection((host,port),timeout=5): pass
address=socket.gethostbyname(host)
s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM);s.settimeout(5)
request=bytearray(32);request[:4]=b'STV\x01'
s.sendto(request, (address,31100))
reply,source=s.recvfrom(512)
assert source[0] == address, source
assert len(reply) == 15 and reply[:4] == b'STV\x02', reply
assert int.from_bytes(reply[13:15], 'big') == 31099, reply
print('PASS: stock TCP services and discovery')
PY
# Own test marker, not fake installed-plugin state. It proves restarts preserve
# arbitrary user/plugin-owned storage while every real Core hash remains stock.
docker exec --user 99:100 "$name" bash -euc 'mkdir -p "$SAGETV_HOME/plugins/stock-preservation-test"; printf sentinel > "$SAGETV_HOME/plugins/stock-preservation-test/marker"'
# Exercise the real official plugin StageCleaner and pre-start hook contract,
# without pretending the owned sentinel is an installed application plugin.
docker exec --user 99:100 "$name" bash -euc '
  cd "$SAGETV_HOME"
  printf remove > plugins/stock-preservation-test/obsolete
  printf upgraded > plugins/stock-preservation-test/incoming
  printf "%s\n" plugins/stock-preservation-test/obsolete > stageddeletes.txt
  printf "%s\n" plugins/stock-preservation-test/incoming plugins/stock-preservation-test/updated > stagedrenames.txt
  printf "#!/bin/sh\nprintf hook-ok > plugins/stock-preservation-test/hook\n" > presage99stocktest
  chmod 0755 presage99stocktest
  touch restart restartsvc
'
bash "$root/tests/runtime-restart-soak.sh" "$name"
docker exec "$name" bash -euc 'test "$(cat "$SAGETV_HOME/plugins/stock-preservation-test/marker")" = sentinel; cd "$SAGETV_HOME"; sha256sum --quiet --check /usr/local/share/sagetv-stock/protected.sha256'
docker exec "$name" bash -euc '
  cd "$SAGETV_HOME"
  test "$(cat plugins/stock-preservation-test/updated)" = upgraded
  test "$(cat plugins/stock-preservation-test/hook)" = hook-ok
  for consumed in plugins/stock-preservation-test/obsolete plugins/stock-preservation-test/incoming stageddeletes.txt stagedrenames.txt restart restartsvc; do
    test ! -e "$consumed"
  done
'
# Deliberately corrupt only this disposable test server and verify startup
# preserves the mismatch for diagnosis instead of silently reseeding Core.
docker stop --time 20 "$name" >/dev/null
docker run --rm --entrypoint bash --mount "type=volume,source=$volume,target=/opt/sagetv" "$image" \
  -euc 'printf mismatch >> /opt/sagetv/server/Sage.jar'
docker start "$name" >/dev/null
for _ in $(seq 1 30); do
  [[ "$(docker inspect "$name" --format '{{.State.Running}}')" == false ]] && break
  sleep 1
done
[[ "$(docker inspect "$name" --format '{{.State.ExitCode}}')" == 31 ]]
docker run --rm --entrypoint bash --mount "type=volume,source=$volume,target=/opt/sagetv" "$image" \
  -euc 'test "$(tail -c 8 /opt/sagetv/server/Sage.jar)" = mismatch'
# A staged Core replacement must also be refused AFTER the official cleaner
# runs, not only on initial entrypoint verification. This one-shot container
# owns its throwaway filesystem and never starts the SageTV application.
docker run --rm --entrypoint bash "$image" -euc '
  test_dir="$(mktemp -d)"
  cp -a /usr/local/share/sagetv-dist/. "$test_dir/"
  cd "$test_dir"
  printf staged-mismatch > incoming
  printf "%s\n" incoming Sage.jar > stagedrenames.txt
  set +e
  SAGETV_HOME="$test_dir" /usr/local/bin/sagetv-stock-launch
  result=$?
  set -e
  test "$result" = 31
  test "$(cat Sage.jar)" = staged-mismatch
'
echo 'PASS: stock non-root runtime/hash/discovery/restart/preservation/plugin lifecycle/mismatch refusal; real plugin install and GPU/playback remain separate gates'
