# syntax=docker/dockerfile:1.7
# Explicit WSL-only experiment. Never used by native Linux/Unraid defaults.
ARG SAGETV_BASE
FROM ${SAGETV_BASE} AS mesa-build
USER root
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    ca-certificates curl xz-utils patch build-essential meson ninja-build pkg-config \
    python3-mako python3-yaml bison flex libdrm-dev libexpat1-dev libelf-dev \
    libva-dev libzstd-dev zlib1g-dev directx-headers-dev \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /build
RUN curl --fail --location --retry 2 https://archive.mesa3d.org/mesa-26.2.4.tar.xz -o mesa.tar.xz \
    && echo 'bce5f7fbebb934373b86c999a064d52fb5065878dc57f287f95346648ec832e9  mesa.tar.xz' | sha256sum -c - \
    && tar -xf mesa.tar.xz
COPY *.patch /build/patches/
RUN cd mesa-26.2.4 \
    && for name in vl-proc-flush video-buffer-resources planar-vpp-fallback hevc-active-references mpeg2-experimental; do \
         patch --batch --fuzz=0 -p1 < /build/patches/mesa-26.2.4-${name}.patch || exit 1; \
       done \
    && meson setup /build/out --prefix=/opt/vibe-wsl-d3d12 --libdir=lib64 \
         -Dbuildtype=release -Db_ndebug=false -Dgallium-drivers=d3d12 -Dvulkan-drivers= \
         -Dplatforms= -Dglx=disabled -Degl=auto -Dgbm=disabled -Dopengl=false \
         -Dgles1=disabled -Dgles2=disabled -Dllvm=disabled -Dgallium-va=enabled \
         -Dvideo-codecs=all -Dbuild-tests=false -Dvalgrind=disabled -Dlibunwind=disabled
RUN ninja -C /build/out -j 3
RUN DESTDIR=/staged ninja -C /build/out install \
    && find /staged/opt/vibe-wsl-d3d12/lib64 -type f -name '*.so*' -exec strip --strip-debug {} +

FROM ${SAGETV_BASE}
COPY --from=mesa-build /staged/opt/vibe-wsl-d3d12/lib64/ /opt/vibe-wsl-d3d12/lib64/
# Explicit additional build context is only the canonical gpu-check directory.
# Update source bytes and launcher together; an inherited version label is not proof.
COPY --from=checker /checker.py /opt/sagetv-gpu-check/source/checker.py
COPY --chmod=0755 --from=checker /checker.py /usr/local/bin/sagetv-gpu-check
LABEL org.sagetv.wsl.mesa="26.2.4-stock016-017-experimental" \
      org.sagetv.wsl.mpeg2="default-off-until-qualified"
# No LIBVA_DRIVERS_PATH default: selecting this driver also requires the overlay.
# No Core/stock-FFmpeg modifications, application add-on seeds or plugin state.
