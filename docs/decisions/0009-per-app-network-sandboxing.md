# 0009: Per-app network sandboxing

Status: step 1 accepted and verified; step 2 proposed (2026-12-24)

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

## Measurement (ISO run 51612813164, commit 93b8556, 2026-12-24)
The VM health check opened a TCP connection to 1.1.1.1:443 as the desktop
user, on the live Fedora 45 image, in both UEFI and Secure Boot boots:

| Where the probe ran | Result |
|---|---|
| plain user process | open |
| `systemd-run --user --scope -p IPAddressDeny=any` | open (not blocked) |
| `systemd-run --scope --uid=<user> -p IPAddressDeny=any` (started by root) | blocked |

The user-scope limitation still holds on Fedora 45. Step 1 (`ushaos-offline`)
also passed: inside the sandbox only loopback exists.

## Step 2 direction (from the measurement)
- **Blocking an app entirely** needs no privilege: `ushaos-offline` already
  does it. Step 2 is only for allow and deny lists.
- **Allow and deny lists** will use a root-started scope, the mechanism that
  blocked. A small helper, guarded by polkit, starts the app as the calling
  user with `IPAddressAllow=`/`IPAddressDeny=` from a per-app policy file.
  Nothing persists on the system except that policy file, which is journaled
  like every other UshaOS file.
- Prototype (experimental, not yet offered in the desktop):
  `ushaos-net <app> -- <program>`, with policies of the form
  `allow <network|localhost|link-local|multicast>`. The root half
  (`ushaos/netscope.py`) validates the app name and the policy, refuses to
  run anything as root, and passes on only the display and session
  variables. The VM health check `net-allow-list` requires an empty policy to
  block and an allowed address to open, and reports the escape measurement.
- nftables cgroupv2 rules stay the fallback if the helper approach fails the
  escape test below.

## Prototype result (ISO run 51624625221, commit a7311a6)
- `net-allow-list`: empty policy blocked, `allow 1.1.1.1/32` open. The
  allow list works.
- Escape measured: from inside an empty-policy scope,
  `systemd-run --user --scope` started a process with open network. The
  user's own service manager is reachable through `XDG_RUNTIME_DIR` and the
  session bus, and it starts processes outside the restricted scope.
  `ushaos-net` therefore limits honest programs only. It is not a sandbox
  against a hostile one, and it is not offered in the desktop until this is
  closed.

## Escape fix verified (ISO run 51635339664, commit 099703d)
Same probe, now through `net-confine`: empty policy blocked, allowed address
open, and `systemd-run --user` from inside fails ("Failed to connect to user
scope bus"), so the escape through the user's service manager is closed.

## Open questions
- Other routes, reviewed (not yet measured):
  - System bus: starting a unit through the system manager needs
    administrator authentication (polkit), so an app cannot do it silently.
  - Portals stay open: the OpenURI portal makes the browser, outside the
    scope, fetch a URL the app chooses. `ushaos-offline` has the same limit.
    Closing it means dropping `org.freedesktop.portal.*` from the proxy,
    which breaks file dialogs. That trade-off goes to the owner with the
    escape result.
- The polkit rule's default: an administrator prompt per launch, or a
  one-time grant per app. This is a usability and security call, so it goes
  to the owner before step 2 ships.
