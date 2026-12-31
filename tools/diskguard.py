"""Disk watcher for the runner host.

Samples free space and, below LOW_GB: records what is using the disk, empties docker json logs, and if that is
not enough, copies the declared deliverables out of every container and kills the containers so the job can
finish and upload. Without this a full disk kills the runner itself and nothing is kept.
usage: diskguard.py OUT_DIR DELIVERABLE_PATH...      env: LOW_GB (8), INTERVAL (15), SAMPLE_SEC (180), CAP_MB (300)
"""
import os, pathlib, shutil, subprocess, sys, time

out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
paths = sys.argv[2:]
LOW = float(os.environ.get("LOW_GB", "8")) * 1e9
INTERVAL = float(os.environ.get("INTERVAL", "15"))
SAMPLE = float(os.environ.get("SAMPLE_SEC", "180"))
CAP = int(os.environ.get("CAP_MB", "300")) * 1024 * 1024
log = open(out / "disk.log", "a", buffering=1)


def sh(cmd, t=120):
    try:
        return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t).stdout.strip()
    except subprocess.TimeoutExpired:
        return "(timeout)"


def free():
    return shutil.disk_usage("/").free


def say(s):
    log.write(time.strftime("%H:%M:%S ") + s + "\n")


def report():
    say(f"free={free() / 1e9:.1f}GB")
    say("dirs:\n" + sh("sudo du -xsh /var/lib/docker/containers /var/lib/docker/overlay2 /var/lib/docker/volumes "
                       "/var/lib/docker/buildkit /var/lib/containerd /tmp $HOME/.cache $GITHUB_WORKSPACE 2>/dev/null"))
    say("containers:\n" + sh("docker ps -as --format '{{.ID}} {{.Image}} {{.Status}} {{.Size}}' | cut -c1-160"))
    for c in sh("docker ps -q").split():
        say(f"inside {c}:\n" + sh(f"docker exec {c} sh -c 'du -xk -d3 / 2>/dev/null | sort -rn | head -12' | cut -c1-160", 45))


def deep():  # slow: only after the containers are safe
    say("big files:\n" + sh("sudo find / -xdev -type f -size +500M -printf '%s %p\\n' 2>/dev/null | sort -rn | head -15 | cut -c1-200", 200))
    say("system df:\n" + sh("docker system df"))


def rescue():
    for i, c in enumerate(sh("docker ps -aq").split()):
        for j, p in enumerate(paths):
            dest = out / "rescue" / f"{time.strftime('%H%M%S')}-c{i}-{j}.tar.gz"
            dest.parent.mkdir(exist_ok=True)
            sh(f"docker cp {c}:'{p.rstrip('/')}' - 2>/dev/null | head -c {CAP} | gzip > '{dest}'", 300)
            if dest.stat().st_size <= 40:
                dest.unlink()
            else:
                say(f"rescued {c}:{p} -> {dest.name} ({dest.stat().st_size} bytes)")


last = 0.0
while True:
    if free() < LOW:
        say(f"LOW free={free() / 1e9:.1f}GB < {LOW / 1e9:.1f}GB")
        rescue()  # first: deliverables are small and must survive whatever happens next
        report()
        sh("sudo sh -c 'truncate -s 0 /var/lib/docker/containers/*/*-json.log'")
        say(f"after log truncation free={free() / 1e9:.1f}GB")
        if free() < LOW:
            sh("docker kill $(docker ps -q) 2>/dev/null")
            say("killed all containers")
            deep()
            time.sleep(float(os.environ.get("COOLDOWN", "120")))  # stay on: the kit may start the task again
    elif time.time() - last > SAMPLE:
        last = time.time()
        report()
    time.sleep(INTERVAL)
