# UshaOS ready-work queue

The highest-priority item comes first. "Ready" means the item can be done now, under existing
authorization, without the owner. Each item names how it will be verified. The
feature scope stays frozen: the `desktop` profile only, and .LEXE stays prerequisites only.

| # | Item | State | Verified by |
|---|------|-------|-------------|
| 13 | ISO: boot test PASS under UEFI and Secure Boot | in progress (CI) | `iso` workflow |
| 14 | ISO remix branding: replace fedora-logos with generic-logos, then verify the boot (release blocker) | ready after 13 | `iso` workflow + screenshot |
| 15 | ISO install-to-disk test: unattended install in QEMU, reboot, health check | ready after 13 | `iso` workflow |
| 16 | Move CI's Fedora container jobs from EOL 41 to 45 | ready | CI |
| 2 | Live crash test in the Fedora container: kill `ushaos apply` during a real dnf transaction, then roll back and compare snapshots | ready | `live-fedora-kde` CI job |
| 6 | Release upgrade: fixture moves from Fedora 41 to 42; plan stays compatible; released packages are reported, never removed | ready | fixture test |
| 8 | Preserve CRLF line endings in KConfig edits | ready, low | KConfig property |
| 9 | Planning performance baseline with about 3000 installed packages; fail on a 5x regression | ready | timed test |
| 11 | Full desktop VM run (`tools/vm-smoke.sh`) | blocked: no VM; container proxy is green | VM log |

Done items move to the commit history; this file lists only open work.
