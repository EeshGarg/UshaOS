# First human boot: technical postmortem

This is the defect record for the first human boot, and it replaces a separate FIRST_BOOT_DEFECTS file. Events come
from [OBSERVATIONS.md](OBSERVATIONS.md) and [RECORDING-INDEX.md](RECORDING-INDEX.md); recording times are given as
mm:ss. Each defect carries one status from this ladder: proposed, implemented, automated test passed, VM verified,
physical hardware verified, human verified, blocked. A status is never raised because code exists.

| # | What happened | Root cause | Fix | Status |
|---|---|---|---|---|
| 1 | Unticking an app in Setup removed Brave and every other selected app, then stopped (16:14 to 16:18) | Setup ran `switch`, which reverts everything and then re-applies. The revert's Flatpak removal succeeded, then `dnf remove` refused because plasma-desktop needed a package, and nothing was put back (confirmed in code) | e4333a9, 7a1d462, 65c2e1e: `apply --disable` removes only what that feature brought and nothing else needs; a failed apply undoes itself (backlog 49) | VM verified under real dnf (VSCodium and Brave); not yet human verified |
| 2 | Setup opened over the language page (05:24 to 05:50), then asked for the root password and failed (06:12) | Its first-run autostart also fired in the first-time-setup session, which runs as a system account before any person or administrator exists | e4333a9, 70b4b2b: first run waits for an account with uid >= UID_MIN (backlog 50) | automated test passed |
| 3 | `sudo dnf update` waited on Setup's Brave install (08:50) | Setup and Discover/dnf compete for the package lock with no coordination; Setup gave no sign of what it was doing | 6a79548: Setup announces its work. The coordinator that queues UshaOS's package work is backlog 53 | partly fixed (6a79548 VM verified: boots pass) |
| 4 | The Server edition became Desktop after a Setup change (16:18) | Setup always switched to `desktop` | 3236c72: Setup keeps the machine's edition (before this build was booted, after its source) | automated test passed |
| 5 | Devices and Drivers was empty: "no PCI devices found" (22:48) | Hyper-V Gen 2 devices are on VMBus, not PCI | 2238655: VMBus devices with their drivers (backlog 52) | automated test passed (Linux); not run on Hyper-V |
| 6 | Virtual Machine Manager seemed not to open | Unknown; no event in the recording index | needs the guest journal or the founder's notes (backlog 51) | proposed |
| 7 | Lexe Builder opened a GTK-style folder window on KDE (16:02) | GTK 3's native chooser uses the KDE portal only with GTK_USE_PORTAL=1 (source-read) | 74b3ea2: the launcher sets it (backlog 54); .LEXE upstream changes proposed | implemented |
| 8 | Shutdown after installation waited on a Plasma service, at least 12 s (04:40) | Not yet investigated | backlog 55 | proposed |
| 9 | Installation took far too long: the founder's largest complaint | Not measured yet | a335e0e, f08f15a: the install test times every stage; candidates in INSTALL_PERFORMANCE.md (backlog 56) | implemented (instrumentation); no measurement yet |
| 10 | No sound device (12:24) | The VM had no audio device (Hyper-V Gen 2 offers none by default): environment, not UshaOS | none; documented in HARDWARE-ENVIRONMENT.md | not a defect |
| 11 | A shared link first showed "This Link No Longer Works" on the host (29:12) | Host side, outside UshaOS | none | not a UshaOS defect |

## What worked

Secure Boot boot, installation to disk, first-time setup, sign-in, the Plasma desktop, networking (about 280 Mbps on
screen; the founder observed about 400 Mbps), Brave install and browsing, 4K video, VLC, Lexe Builder, display
scaling, and writing and exporting a document. The founder: "The operating system works."

## Lessons

- An undo must never be broader than the change it reverses. Setup used the most powerful tool, a full revert, for
  the smallest change.
- Autostart runs in every graphical session, including the system's own first-time-setup session.
- Automated boots passed all three modes, yet none of these defects was caught. Each needs a check in the human-boot
  regression suite (backlog 57), driven by the installed system rather than the live session.
