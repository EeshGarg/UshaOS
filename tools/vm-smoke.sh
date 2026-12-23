#!/usr/bin/env bash
# End-to-end check for a DISPOSABLE Fedora KDE VM or container (snapshot VMs first).
# Never run on a workstation. Usage, as root inside the target from a checkout:
#   USHAOS_DISPOSABLE_VM=1 tools/vm-smoke.sh [profile]
set -euo pipefail
[[ "${USHAOS_DISPOSABLE_VM:-}" == 1 ]] || { echo "set USHAOS_DISPOSABLE_VM=1 to confirm this is a throwaway VM" >&2; exit 2; }

# Fail closed: an unknown environment counts as bare metal.
isolated=""
if [[ -f /run/.containerenv || -f /.dockerenv ]]; then isolated=container
elif command -v systemd-detect-virt >/dev/null; then
  v="$(systemd-detect-virt || true)"; [[ -n "$v" && "$v" != none ]] && isolated="$v"
fi
[[ -n "$isolated" ]] || { echo "refusing: cannot confirm a VM or container" >&2; exit 2; }
echo "isolation: $isolated"

profile="${1:-desktop}"
u() { python3 -m ushaos "$@"; }
snap() { rpm -qa --queryformat '%{NAME}\n' | sort; sha256sum /etc/xdg/kdeglobals 2>/dev/null || echo "kdeglobals absent"; }
before="$(snap)"

u plan --profile "$profile"
u apply --profile "$profile" --yes
u plan --profile "$profile" | tee /tmp/ushaos-replan.txt
grep -q "no changes" /tmp/ushaos-replan.txt || { echo "FAIL: not idempotent" >&2; exit 1; }
u rollback --yes | tee /tmp/ushaos-rollback.txt
# Packages dnf protects from removal are kept by design and reported; accept exactly those.
kept="$(sed -n 's/^kept protected //p' /tmp/ushaos-rollback.txt | tr ' ' '\n' | sed '/^$/d')"
after="$(snap | grep -vxF -f <(printf '%s\n' "${kept:-__none__}"))"
[[ -n "$kept" ]] && echo "kept protected (expected): $(echo $kept)"
if [[ "$before" == "$after" ]]; then echo "PASS: apply, idempotent re-plan, rollback restored packages and KDE defaults"
else diff <(echo "$before") <(echo "$after") || true; echo "FAIL: rollback drift (dependency cleanup?)" >&2; exit 1; fi
