#!/bin/bash
# Removes preinstalled toolchains and images the tasks never use. A private runner starts with ~33 GB free, and
# building one app-state task environment needs more than that. Swap is kept (the runner has little memory).
sudo rm -rf /usr/share/dotnet /usr/local/lib/android /opt/ghc /usr/local/.ghcup /usr/local/share/boost \
  /opt/hostedtoolcache /usr/local/share/chromium /usr/local/share/powershell /usr/share/swift /usr/lib/jvm \
  /usr/local/julia* /opt/az /usr/share/miniconda /usr/local/share/vcpkg /usr/local/lib/node_modules || true
docker image prune -af >/dev/null 2>&1 || true
docker builder prune -af >/dev/null 2>&1 || true
df -h /
