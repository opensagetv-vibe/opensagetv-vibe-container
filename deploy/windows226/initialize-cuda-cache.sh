#!/usr/bin/env bash
# WSL226 deployment state only; never modify stock files or appdata ownership.
set -euo pipefail
[[ ${1:-} == --commission-sagetv-wsl && $# == 1 ]]
[[ ${WSL_DISTRO_NAME:-} == SageTV-GPU ]]
[[ $(id -u) == 0 ]]
for parent in /srv /srv/sagetv226 /srv/sagetv226/appdata; do
  [[ -d "$parent" && ! -L "$parent" ]]
done
[[ $(realpath /srv/sagetv226/appdata) == /srv/sagetv226/appdata ]]
[[ $(docker inspect sagetv226-wsl --format '{{range .Mounts}}{{if eq .Destination "/opt/sagetv"}}{{.Source}}{{end}}{{end}}') == /srv/sagetv226/appdata ]]
for cache in /srv/sagetv226/appdata/.nv /srv/sagetv226/appdata/.nv/ComputeCache; do
  if [[ -e "$cache" || -L "$cache" ]]; then
    [[ -d "$cache" && ! -L "$cache" ]]
    [[ $(stat -c '%u:%g:%a' "$cache") == 1000:1000:700 ]]
  else
    install -d -o 1000 -g 1000 -m 0700 -- "$cache"
  fi
  stat -c '%n %u:%g %a' "$cache"
done
