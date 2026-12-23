#!/usr/bin/env bash
# End-to-end check for a DISPOSABLE Fedora KDE VM (snapshot it first).
# Never run on a workstation. Usage, as root inside the VM from a checkout:
#   USHAOS_DISPOSABLE_VM=1 tools/vm-smoke.sh [profile]
set -euo pipefail
[[ "${USHAOS_DISPOSABLE_VM:-}" == 1 ]] || { echo "set USHAOS_DISPOSABLE_VM=1 to confirm this is a throwaway VM" >&2; exit 2; }
[[ "$(systemd-detect-virt)" != none ]] || { echo "refusing: not a virtual machine" >&2; exit 2; }
profile="${1:-desktop}"
u() { python3 -m ushaos "$@"; }

snap() { rpm -qa --queryformat '%{NAME}\n' | sort; sha256sum /etc/xdg/kdeglobals 2>/dev/null || echo "kdeglobals absent"; }
before="$(snap)"

u plan --profile "$profile"
u apply --profile "$profile" --yes
u plan --profile "$profile" | tee /tmp/ushaos-replan.txt
grep -q "no changes" /tmp/ushaos-replan.txt || { echo "FAIL: not idempotent" >&2; exit 1; }
u rollback --yes
after="$(snap)"
if [[ "$before" == "$after" ]]; then echo "PASS: apply, idempotent re-plan, rollback restored packages and KDE defaults"
else diff <(echo "$before") <(echo "$after") || true; echo "FAIL: rollback drift (dependency cleanup?)" >&2; exit 1; fi
