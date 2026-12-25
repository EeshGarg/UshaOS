#!/usr/bin/env bash
# Smoke check for the `vpn` feature: the installed Proton CLI offers the exact
# commands Rapid Auto VPN calls. No sign-in and no connection is attempted.
# The CLI needs a session bus even for --help; a desktop always has one.
set -euo pipefail
rpm -q proton-vpn-cli
if [[ -z "${DBUS_SESSION_BUS_ADDRESS:-}" ]]; then exec dbus-run-session -- bash "$0"; fi
for c in connect disconnect status; do protonvpn "$c" --help >/dev/null || { echo "FAIL: protonvpn $c" >&2; exit 1; }; done
help="$(protonvpn connect --help)"
[[ "$help" == *--country* ]] || { echo "FAIL: no --country option" >&2; exit 1; }
echo "PASS: protonvpn connect/disconnect/status present"
