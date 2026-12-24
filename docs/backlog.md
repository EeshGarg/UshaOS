# UshaOS ready-work queue

The highest-priority item comes first. "Ready" means the item can be done now, under existing
authorization, without the owner. Each item names how it will be verified. The
feature scope stays frozen: the `desktop` profile only, and .LEXE stays prerequisites only.

| # | Item | State | Verified by |
|---|------|-------|-------------|
| 15 | ISO install-to-disk test: kickstart install in QEMU via `anaconda --liveinst --cmdline`, then boot the disk and check it (`tools/install-test.sh`) | in progress (CI) | `iso` workflow |
| 17 | ISO updates: on the installed VM, `dnf upgrade --refresh` from Fedora mirrors, reboot, health check PASS and `ushaos plan` still empty | in progress (CI, after 15; `USHAOS_UPDATE_TEST=1 tools/install-test.sh`) | `iso` workflow |
| 18 | ISO byte reproducibility, upstream share: KIWI's SOURCE_DATE_EPOCH mode (mtime clamping, seeded erofs UUIDs) crashes on Fedora's live description: `_generate_seed_uuid` runs `reduce()` over an empty label (TypeError, kiwi/filesystem/base.py, KIWI 11.1.31). Report upstream with that reproducer; until fixed, only UshaOS's own step gets the epoch. Then dispatch two builds of one commit and `rootfs-diff` them | ready (upstream report) |
| 11 | Full desktop VM run (`tools/vm-smoke.sh`) | blocked: no VM; container proxy is green | VM log |

Owner decision pending (not ready work), seen in the verified live desktop screenshot:
os-release still reads "Fedora Linux 45 (KDE Plasma Desktop Edition)", so the
Welcome Center says "Welcome to Fedora Linux!", and the installer's icon is the
Fedora mark (shipped by Anaconda, not fedora-logos). Whether the remix keeps
`fedora-release-*` or switches to `generic-release`/an UshaOS identity, and how
to treat the installer icon, is a branding/trademark call for the owner.

Done items move to the commit history; this file lists only open work.
