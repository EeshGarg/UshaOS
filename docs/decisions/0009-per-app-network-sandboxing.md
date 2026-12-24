# 0009: Per-app network sandboxing

Status: proposed, 2026-12-24 (research; nothing ships until each step's test passes)

## Context
The 2026-12-24 directive asks for network sandboxing per app. The real
failure: firewalld (Fedora), ufw (Ubuntu) and the Windows and macOS defaults
filter by port and zone, not by program. Flatpak can only turn an app's network
on or off, and only for Flatpak apps. None of the ten competitors we surveyed
offers more (`competitors/README.md`).

Candidates, checked on 2026-12-24:

| Mechanism | Per app | Privilege | Status |
|---|---|---|---|
| `bwrap --unshare-net` (bubblewrap, already in the image) | on or off | none | proven; the health check already runs bwrap |
| systemd `IPAddressDeny=` on a user scope | allow or deny lists | user | reported not to block traffic under `systemd-run --user` ([systemd-devel, 2022-12](https://lists.freedesktop.org/archives/systemd-devel/2022-December/048664.html)); works for system units ([design](https://0pointer.net/blog/ip-accounting-and-access-lists-with-systemd.html)) |
| nftables `socket cgroupv2` matching on the app's systemd scope | allow or deny lists | root | kernel mechanism; nft resolves the cgroup path when the rule loads, so the cgroup must already exist (to verify) |
| OpenSnitch (interactive application firewall) | prompts per connection | root daemon | not in Fedora's repositories; upstream RPMs; SELinux problems reported ([wiki](https://github.com/evilsocket/opensnitch/wiki/Installation), [Fedora discussion](https://discussion.fedoraproject.org/t/opensnitch-anyone-using-could-it-be-packaged-for-fedora/114826)) |

## Proposal
1. **Offline mode first.** An "Offline" launch action opens any app with no
   network at all, through `bwrap --unshare-net`. No privilege, no new
   package, nothing on the system changes.
   - Test: the sandboxed program cannot reach the network while the same
     program outside the sandbox can.
2. **Allow and deny lists next.** These need a system-level mechanism.
   Prototype, in a container test, either a root-started scope with
   `IPAddressDeny=` (through a polkit-guarded helper) or nftables cgroupv2
   rules on the per-app scopes that KDE already creates. Choose by the test
   result. The rules would be journaled and reversible like every other
   UshaOS action.
3. **OpenSnitch** only by an owner decision on its third-party repository
   (CLAUDE.md). It remains the reference for the prompt-on-connect experience.

## Open questions
- Does the `IPAddressDeny=` limitation for user scopes still hold on Fedora
  45's systemd? Measure it; do not assume it.
- Under step 2, can an app escape by starting a helper outside its scope?
  The adversarial tester's case.
