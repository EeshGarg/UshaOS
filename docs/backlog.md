# UshaOS ready-work queue

The highest-priority item comes first. "Ready" means the item can be done now, under existing
authorization, without the owner. Each item names how it will be verified. The
feature scope stays frozen: the `desktop` profile only, and .LEXE stays prerequisites only.

| # | Item | State | Verified by |
|---|------|-------|-------------|
| 14 | ISO branding: capture the KDE desktop in the boot screenshot (display is woken before the screendump), then review visually | in progress (CI) | `iso` workflow screenshot |
| 15 | ISO install-to-disk test: kickstart install in QEMU via `anaconda --liveinst --cmdline`, then boot the disk and check it (`tools/install-test.sh`) | in progress (CI) | `iso` workflow |
| 2 | Live crash test in the Fedora container: kill `ushaos apply` during a real dnf transaction, then roll back and compare snapshots | ready | `live-fedora-kde` CI job |
| 11 | Full desktop VM run (`tools/vm-smoke.sh`) | blocked: no VM; container proxy is green | VM log |

Owner decision pending (not ready work): os-release still reads "Fedora Linux 45 (KDE Plasma Desktop Edition)". Whether a remix keeps `fedora-release-*` or switches to `generic-release` is a branding/trademark call for the owner.

Done items move to the commit history; this file lists only open work.
