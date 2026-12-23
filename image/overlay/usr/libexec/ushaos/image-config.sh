#!/bin/bash
# Runs inside the image chroot from the Fedora descriptions' config.sh.
# The image is the Chameleon desktop profile applied through the normal,
# journaled path, so a booted system's first `ushaos plan` is empty.
set -euo pipefail
echo "UshaOS: applying the desktop profile (hardware-neutral, .LEXE enabled)"
args=(--no-hardware)
ushaos "${args[@]}" plan --enable lexe
# Every package must already come from the image definition: no network dnf
# from inside the build chroot.
ushaos "${args[@]}" plan --enable lexe --json | python3 -c '
import json, sys
acts = json.load(sys.stdin)["actions"]
pk = [a for a in acts if a["op"] in ("install", "remove")]
sys.exit(f"image definition is missing packages: {pk}" if pk else 0)'
ushaos "${args[@]}" apply --enable lexe --yes
ushaos "${args[@]}" plan | grep -q "no changes"
# Bytecode that validates by source hash, not mtime, so rebuilds match.
python3 -m compileall -q -f --invalidation-mode checked-hash /usr/lib/ushaos
# Presets (/usr/lib/systemd/*-preset/80-ushaos.preset) keep these enabled
# even if presets are re-applied later; enable now as well, and prove it.
systemctl enable ushaos-healthcheck.service
systemctl --global enable lexe-integrate.service
systemctl is-enabled ushaos-healthcheck.service
