# 0011: Rapid Auto VPN is supported through the opt-in `vpn` feature

Status: accepted (owner request), 2026-12-24

## Context
Rapid Auto VPN turns a VPN on by itself when the machine leaves a network the
user trusts. It drives the provider's official client and stores no
credentials. The real failure it fixes: a laptop joins hotel or airport Wi-Fi
and stays unprotected until the user remembers the VPN.

It needs Proton VPN's official Linux CLI (`protonvpn`), which is not in
Fedora's repositories. Proton publishes `proton-vpn-cli` in its own.

## Decision
1. Opt-in feature `vpn` (`ushaos apply --enable vpn`), also in UshaOS Setup.
   It installs `proton-vpn-cli` and nothing from the GUI: Proton's CLI cannot
   run beside its GUI app.
2. Third-party repository, as for Brave: written with `gpgcheck=1` and a key
   pinned in the manifest. Fingerprint
   `D3AA 11B3 B1BF B96D F3CA 26A2 D59C E240 EB3E E0B0`, as published on
   Proton's Fedora support page.
3. UshaOS does not ship Rapid Auto VPN itself yet, because it has no released
   package. As with .LEXE (ADR 0003), UshaOS provides the prerequisites and
   the per-user program installs its own systemd user service.
4. UshaOS never signs in, connects or changes the kill switch.

## Consequences
- Proton uses one key per Fedora release. The pinned key is Fedora 45's, so on
  other releases the install fails the signature check. Moving to a new Fedora
  release means pinning its key.
- The CLI needs a desktop session (Proton: headless setups are unsupported).
- Live CI installs it, checks the commands Rapid Auto VPN uses, and rolls back.
  A real connection needs an account and is not tested in CI.
- Proton's daemon package starts its service while installing and fails the
  whole dnf transaction if systemd is not running (seen in CI). CI sets
  `SYSTEMD_OFFLINE=1` for that step, so the running service is unverified. An
  image build that enables `vpn` would need the same.

## Revisit when
Rapid Auto VPN has a release to pin, or UshaOS moves past Fedora 45.
