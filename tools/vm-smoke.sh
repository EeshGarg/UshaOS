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
read -r -a extra <<< "${USHAOS_PLAN_ARGS:-}"  # e.g. "--enable lexe"
u() { python3 -m ushaos "$@"; }
snap() { rpm -qa --queryformat '%{NAME}.%{ARCH}\n' | sort; sha256sum /etc/xdg/kdeglobals 2>/dev/null || echo "kdeglobals absent"
  stat -c '%F %N' /etc/os-release; sha256sum /etc/os-release  # Fedora's link must come back, not a copy
  { find /var/lib/flatpak/app /var/lib/flatpak/runtime -mindepth 1 -maxdepth 1 2>/dev/null || true; } | sort; }
before="$(snap)"

u plan --profile "$profile" "${extra[@]}"
u apply --profile "$profile" "${extra[@]}" --yes
grep -qx 'NAME="UshaOS"' /etc/os-release && grep -qx 'ID=fedora' /etc/os-release \
  || { echo "FAIL: identity not applied" >&2; cat /etc/os-release >&2; exit 1; }
u plan --profile "$profile" | tee /tmp/ushaos-replan.txt
not_idempotent() {  # name the owner of every file the re-plan wants to change again
  sed -n 's/^file *\(\/[^ ]*\).*/\1/p' /tmp/ushaos-replan.txt | while read -r f; do
    echo "re-plan touches $f: owned by $(rpm -qf "$f" 2>/dev/null || echo 'no package'); $(ls -l "$f" 2>&1)"
  done
  echo "FAIL: not idempotent" >&2; exit 1; }
grep -q "no changes" /tmp/ushaos-replan.txt || not_idempotent
if [[ -n "${USHAOS_SMOKE_CHECK:-}" ]]; then bash "$USHAOS_SMOKE_CHECK"; fi  # e.g. tools/vm-guest-check.sh
if [[ -n "${USHAOS_SMOKE_DISABLE:-}" ]]; then  # untick one feature (backlog 49), then revert to plain Fedora
  apps() { flatpak list --system --app --columns=application 2>/dev/null | sort; }
  pkgs_on="$(rpm -qa --queryformat '%{NAME}\n' | sort)"; apps_on="$(apps)"
  u apply --profile "$profile" --disable "$USHAOS_SMOKE_DISABLE" --yes | tee /tmp/ushaos-disable.txt
  u plan --profile "$profile" | tee /tmp/ushaos-replan.txt
  grep -q "no changes" /tmp/ushaos-replan.txt || { echo "FAIL: disable $USHAOS_SMOKE_DISABLE not converged" >&2; exit 1; }
  u features --profile "$profile" | grep -qx "$USHAOS_SMOKE_DISABLE off" \
    || { echo "FAIL: $USHAOS_SMOKE_DISABLE still on" >&2; exit 1; }
  # Only removals, and nothing the desktop needs: what dnf took must be a subset of what was there.
  pkgs_off="$(rpm -qa --queryformat '%{NAME}\n' | sort)"
  gained="$(comm -13 <(echo "$pkgs_on") <(echo "$pkgs_off"))"
  [[ -z "$gained" ]] || { echo "FAIL: disabling installed: $gained" >&2; exit 1; }
  rpm -q plasma-desktop >/dev/null 2>&1 || ! grep -qx plasma-desktop <<<"$pkgs_on" \
    || { echo "FAIL: disabling removed plasma-desktop" >&2; exit 1; }
  apps_off="$(apps)"
  [[ -z "$(comm -13 <(echo "$apps_on") <(echo "$apps_off"))" ]] || { echo "FAIL: disabling added a Flatpak app" >&2; exit 1; }
  echo "disable $USHAOS_SMOKE_DISABLE removed: $(comm -23 <(echo "$pkgs_on") <(echo "$pkgs_off") | tr '\n' ' ')" \
    "apps: $(comm -23 <(echo "$apps_on") <(echo "$apps_off") | tr '\n' ' ')"
  [[ -n "$(comm -23 <(printf '%s\n%s\n' "$pkgs_on" "$apps_on" | sort) <(printf '%s\n%s\n' "$pkgs_off" "$apps_off" | sort))" ]] \
    || { echo "FAIL: disabling $USHAOS_SMOKE_DISABLE removed nothing" >&2; exit 1; }
  u revert --yes | tee /tmp/ushaos-rollback.txt
elif [[ -n "${USHAOS_SMOKE_SWITCH:-}" ]]; then  # profile switch away and back, then revert
  for target in "$USHAOS_SMOKE_SWITCH" "$profile"; do
    u switch "$target" --yes
    u plan --profile "$target" | tee /tmp/ushaos-replan.txt
    grep -q "no changes" /tmp/ushaos-replan.txt || { echo "FAIL: switch to $target not converged" >&2; exit 1; }
  done
  u revert --yes | tee /tmp/ushaos-rollback.txt
else
  u rollback --yes | tee /tmp/ushaos-rollback.txt
fi
# Report what dnf kept, but do not excuse it: an exact restore is required.
kept="$(sed -n 's/^kept by dnf //p' /tmp/ushaos-rollback.txt | tr ' ' '\n' | sed '/^$/d')"
after="$(snap)"
[[ -n "$kept" ]] && echo "dnf kept: $(echo $kept)"
if [[ "$before" == "$after" ]]; then echo "PASS: apply, idempotent re-plan${USHAOS_SMOKE_SWITCH:+, switch to $USHAOS_SMOKE_SWITCH and back}${USHAOS_SMOKE_DISABLE:+, disable $USHAOS_SMOKE_DISABLE and revert}, restore of packages and KDE defaults"
else diff <(echo "$before") <(echo "$after") || true; echo "FAIL: rollback drift (dependency cleanup?)" >&2; exit 1; fi
