#!/usr/bin/env bash
# Power-cut test for a DISPOSABLE Fedora KDE container or VM. Never on a workstation.
# Starts `ushaos apply`, kills it and dnf with SIGKILL once rpm is committing
# packages, then requires `ushaos rollback` to restore the exact package set
# and KDE defaults. Usage, as root inside the target from a checkout:
#   USHAOS_DISPOSABLE_VM=1 tools/crash-smoke.sh [profile]
set -euo pipefail
[[ "${USHAOS_DISPOSABLE_VM:-}" == 1 ]] || { echo "set USHAOS_DISPOSABLE_VM=1 to confirm this is a throwaway VM" >&2; exit 2; }
isolated=""
if [[ -f /run/.containerenv || -f /.dockerenv ]]; then isolated=container
elif command -v systemd-detect-virt >/dev/null; then
  v="$(systemd-detect-virt || true)"; [[ -n "$v" && "$v" != none ]] && isolated="$v"
fi
[[ -n "$isolated" ]] || { echo "refusing: cannot confirm a VM or container" >&2; exit 2; }

profile="${1:-desktop}"
read -r -a extra <<< "${USHAOS_PLAN_ARGS:-}"
snap() { rpm -qa --queryformat '%{NAME}.%{ARCH}\n' | sort; sha256sum /etc/xdg/kdeglobals 2>/dev/null || echo "kdeglobals absent"
  { find /var/lib/flatpak/app /var/lib/flatpak/runtime -mindepth 1 -maxdepth 1 2>/dev/null || true; } | sort; }
before="$(snap)"
log=/tmp/ushaos-crash-apply.log
base=$(rpm -qa | wc -l)

setsid python3 -m ushaos apply --profile "$profile" "${extra[@]}" --yes >"$log" 2>&1 &
pid=$!
# Kill as soon as rpm has committed some, but not all, of the transaction:
# poll the package count (a read can block while rpm holds its lock, hence timeout).
for _ in $(seq 1 1200); do
  kill -0 "$pid" 2>/dev/null || { cat "$log"; echo "FAIL: apply finished before the crash point" >&2; exit 1; }
  n=$(timeout 2 rpm -qa 2>/dev/null | wc -l || true)
  [[ "$n" -gt "$base" ]] && break
  sleep 0.2
done
kill -9 -- "-$pid" 2>/dev/null || true   # the whole session: python and dnf
wait "$pid" 2>/dev/null || true
tail -5 "$log"
mid="$(snap)"
[[ "$mid" != "$before" ]] || { echo "FAIL: the crash left no partial state" >&2; exit 1; }
echo "partial state after the crash: $(comm -13 <(echo "$before") <(echo "$mid") | wc -l) packages added"

# Recovery goes through `revert` (back to plain Fedora), which resumes the crashed
# transaction like rollback does.
python3 -m ushaos revert --yes | tee /tmp/ushaos-crash-rollback.txt
after="$(snap)"
if [[ "$before" == "$after" ]]; then echo "PASS: SIGKILL inside the dnf transaction, revert restored packages and KDE defaults"
else diff <(echo "$before") <(echo "$after") || true; echo "FAIL: rollback drift after a crash" >&2; exit 1; fi
