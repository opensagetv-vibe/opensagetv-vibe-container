ARG UBUNTU_VERSION=26.04
FROM ubuntu:${UBUNTU_VERSION} AS production
ENV DEBIAN_FRONTEND=noninteractive JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64 \
    SAGETV_HOME=/opt/sagetv/server JAVA_MEM_MB=2048 PUID=99 PGID=100 TZ=America/Chicago \
    SAGETV_LAUNCHER=/usr/local/bin/sagetv-stock-launch TINI_SUBREAPER=1
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
RUN apt-get -o Acquire::Retries=5 update \
 && apt-get -o Acquire::Retries=5 install -y --no-install-recommends \
    bash ca-certificates coreutils findutils fontconfig gosu iproute2 \
    libasound2t64 libavc1394-0 libfreetype6 libgif7 libiec61883-0 \
    libharfbuzz0b libjpeg-turbo8 libnsl2 libpng16-16t64 libraw1394-11 libtiff6 \
    libva2 libva-drm2 libvpl2 libmfx-gen1.2 libx11-6 libxext6 libxi6 libxrender1 \
    libxtst6 intel-media-va-driver-non-free mesa-va-drivers mesa-vulkan-drivers \
    openjdk-11-jre-headless procps tini tzdata \
 && rm -rf /var/lib/apt/lists/* \
 && useradd --system --create-home --home-dir /opt/sagetv --shell /bin/bash sagetv
# Official9.2.17 ffmpeg links libfaad.so.2; retain the OS codec dependency
# rather than replace or rebuild the stock executable. Stock discovery also
# invokes ifconfig for interface/MAC identity, so net-tools is a production
# dependency, not merely a debug convenience. Do not patch Core to remove it.
RUN apt-get -o Acquire::Retries=5 update \
 && apt-get -o Acquire::Retries=5 install -y --no-install-recommends libfaad2 net-tools \
 && rm -rf /var/lib/apt/lists/*
# Exact official binaries only. OS/GPU packages above are NOT application
# add-ons. No third-party JAR, transcoder, importer or plugin registration seed.
COPY artifacts/stock/server/ /usr/local/share/sagetv-dist/
COPY artifacts/stock/stock-release.json artifacts/stock/protected.sha256 /usr/local/share/sagetv-stock/
COPY modern/rootfs/usr/local/bin/gpu-check modern/rootfs/usr/local/bin/sagetv-supervisor /usr/local/bin/
COPY modern/stock-rootfs/ /
RUN chmod 0755 /usr/local/bin/sagetv-stock-* /usr/local/bin/gpu-check /usr/local/bin/sagetv-supervisor \
 && cd /usr/local/share/sagetv-dist \
 && sha256sum --check /usr/local/share/sagetv-stock/protected.sha256 \
 && mkdir -p /opt/sagetv/server /var/media /var/mediaext /var/tv
ARG SOURCE_REVISION=unknown
ARG RUNTIME_ENVIRONMENT_FINGERPRINT=unknown
LABEL org.opencontainers.image.title="SageTV Stock - modern Vibe runtime" \
      org.opencontainers.image.source="https://github.com/opensagetv-vibe/opensagetv-vibe-container" \
      org.opencontainers.image.revision="${SOURCE_REVISION}" \
      org.opencontainers.image.version="9.2.17" \
      org.opensagetv.vibe.core.flavor="stock" \
      org.opensagetv.vibe.core.jar.sha256="d76ded981b9bc51e25b9cec821b6abeb771b46c2996dc45e453349b5e703fcb0" \
      org.opensagetv.vibe.runtime-environment.fingerprint="${RUNTIME_ENVIRONMENT_FINGERPRINT}"
VOLUME ["/opt/sagetv", "/var/media", "/var/mediaext", "/var/tv"]
EXPOSE 42024/tcp 7818/tcp 8270/udp 31100/udp 31099/tcp 16867/udp 16869/udp 16881/udp 8080/tcp
HEALTHCHECK --interval=15s --timeout=5s --start-period=60s --retries=3 \
 CMD pgrep -f 'java.*sage.Sage' >/dev/null && bash -c 'exec 3<>/dev/tcp/127.0.0.1/42024' || exit 1
ENTRYPOINT ["/usr/bin/tini", "--", "/usr/local/bin/sagetv-stock-entrypoint"]

FROM production AS debug
RUN apt-get -o Acquire::Retries=5 update \
 && apt-get -o Acquire::Retries=5 install -y --no-install-recommends \
    binutils file gdb iputils-ping jq less lsof net-tools strace vainfo \
 && rm -rf /var/lib/apt/lists/*
ENV SAGETV_DEBUG_IMAGE=true
