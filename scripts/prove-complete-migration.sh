#!/usr/bin/env bash
# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
set -euo pipefail
cd "$(dirname "$0")/.."
candidate=${AUGMENTOR_DEBIAN_ARTIFACTS:-"$PWD/outputs/debian"}
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
python3 - "$work" <<'PY'
from pathlib import Path
import runpy, subprocess, sys
baseline = runpy.run_path('scripts/stage-lifecycle-baseline.py')
prefix, url, checksum, _ = baseline['BASELINES']['0.2.13']
work = Path(sys.argv[1])
archive = work/'baseline.tar.gz'
subprocess.run(['curl','-fsSL','--retry','2','-o',archive,url],check=True)
if baseline['digest'](archive) != checksum:
    raise ValueError('Public installer checksum mismatch')
subprocess.run(['tar','-xzf',archive,'-C',work],check=True)
(work/prefix).rename(work/'bundle')
PY
image=$(python3 -c 'import json;print(json.load(open("release/runtime.json"))["debianImage"])')
"${AUGMENTOR_CONTAINER_ENGINE:-docker}" run --rm -i \
    -v "$work/bundle:/bundle:ro" -v "$candidate:/candidate:ro" \
    -v "$PWD/release/prove-complete-container.sh:/install.sh:ro" \
    -v "$PWD/release/prove-complete-migration.py:/migration.py:ro" "$image" bash -seu <<'CONTAINER'
export DEBIAN_FRONTEND=noninteractive
bash /install.sh
migration() {
    runuser -u reviewer -- env XDG_RUNTIME_DIR=/tmp/augmentor-reviewer-runtime QT_QPA_PLATFORM=offscreen python3 -B /migration.py "$1"
}
migration initial
apt-get install -y --no-install-recommends /candidate/augmentor-runtime_*_amd64.deb /candidate/augmentor-desktop_*_amd64.deb
migration upgrade
apt-get install --allow-downgrades -y --no-install-recommends /bundle/augmentor-runtime_*_amd64.deb /bundle/augmentor-desktop_*_amd64.deb
migration rollback
echo PASSED-MIGRATION
CONTAINER
