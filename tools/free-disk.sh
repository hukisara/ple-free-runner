#!/bin/bash
# Removes preinstalled toolchains and images the tasks never use. A private runner starts with ~33 GB free, and
# building one app-state task environment needs more than that. Swap is kept (the runner has little memory).
sudo rm -rf /usr/share/dotnet /usr/local/lib/android /opt/ghc /usr/local/.ghcup /usr/local/share/boost \
  /opt/hostedtoolcache /usr/local/share/chromium /usr/local/share/powershell /usr/share/swift /usr/lib/jvm \
  /usr/local/julia* /opt/az /usr/share/miniconda /usr/local/share/vcpkg /usr/local/lib/node_modules || true
docker image prune -af >/dev/null 2>&1 || true
docker builder prune -af >/dev/null 2>&1 || true
df -h /
# CLASSIC_STORE=1: use the overlay2 store instead of the containerd store, which keeps each layer both
# compressed and unpacked.
if [ "${CLASSIC_STORE:-0}" = "1" ]; then
  sudo python3 -c 'import json,pathlib; p=pathlib.Path("/etc/docker/daemon.json"); d=json.loads(p.read_text()) if p.exists() else {}; d.setdefault("features",{})["containerd-snapshotter"]=False; p.write_text(json.dumps(d))'
  sudo systemctl restart docker
  docker info -f 'storage: {{.Driver}} {{.DriverStatus}}'
  docker image prune -af >/dev/null 2>&1 || true
  sudo rm -rf /var/lib/containerd/io.containerd.content.v1.content/blobs 2>/dev/null || true
  sudo systemctl restart containerd docker
  df -h /
fi
