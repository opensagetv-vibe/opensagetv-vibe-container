#!/bin/bash
# STOCK-011: dedicated Ubuntu WSL host only. Never run in the SageTV image.
set -euo pipefail
[[ ${1:-} == --commission-sagetv-wsl ]] || { echo 'Explicit commissioning flag required' >&2; exit 2; }
[[ $EUID == 0 && $(uname -r) == *microsoft-standard-WSL2* && -c /dev/dxg ]]
[[ ${WSL_DISTRO_NAME:-} == SageTV-GPU ]]
. /etc/os-release
[[ $ID == ubuntu && $VERSION_ID == 24.04 ]]
[[ $(cat /proc/1/comm) == systemd ]] || { echo 'Enable systemd in this dedicated distro first' >&2; exit 3; }
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y ca-certificates curl gnupg cifs-utils jq
install -m 0755 -d /etc/apt/keyrings
curl --fail --silent --show-error --location https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
gpg --show-keys /etc/apt/keyrings/docker.asc
chmod a+r /etc/apt/keyrings/docker.asc
printf '%s\n' 'Types: deb' 'URIs: https://download.docker.com/linux/ubuntu' \
 'Suites: noble' 'Components: stable' 'Signed-By: /etc/apt/keyrings/docker.asc' \
 > /etc/apt/sources.list.d/docker.sources
apt-get update
apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
systemctl enable --now docker
# GPU userspace injection only; NEVER install a Linux NVIDIA kernel driver.
curl --fail --silent --show-error --location https://nvidia.github.io/libnvidia-container/gpgkey \
 | gpg --dearmor --yes --output /usr/share/keyrings/nvidia-container-toolkit-keyring.gpg
curl --fail --silent --show-error --location https://nvidia.github.io/libnvidia-container/stable/deb/nvidia-container-toolkit.list \
 | sed 's#deb https://#deb [signed-by=/usr/share/keyrings/nvidia-container-toolkit-keyring.gpg] https://#g' \
 > /etc/apt/sources.list.d/nvidia-container-toolkit.list
apt-get update
apt-get install -y nvidia-container-toolkit
[[ $(docker ps -aq | wc -l) == 0 ]] || { echo 'Preserve existing Docker workloads; inspect before runtime reconfiguration' >&2; exit 4; }
nvidia-ctk runtime configure --runtime=docker
systemctl restart docker
docker version
docker compose version
/usr/lib/wsl/lib/nvidia-smi --query-gpu=name,uuid,driver_version --format=csv,noheader
# This proves installation/identity, NOT video API or transcoding capability.
