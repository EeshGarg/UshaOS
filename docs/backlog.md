# UshaOS ready-work queue

The highest-priority item comes first. "Ready" means the item can be done now, under existing
authorization, without the owner. Each item names how it will be verified. The
feature scope stays frozen: the `desktop` profile only, and .LEXE stays prerequisites only.

| # | Item | State | Verified by |
|---|------|-------|-------------|
| 18 | ISO byte reproducibility, upstream share: UshaOS's own share is done (ADR 0005, two builds of one commit). The rest needs KIWI's SOURCE_DATE_EPOCH mode, which crashes on Fedora's empty live-root label (`_generate_seed_uuid`, kiwi/filesystem/base.py, KIWI 11.1.31) | blocked: upstream report needs owner approval |
| 11 | Full desktop VM run (`tools/vm-smoke.sh`) | blocked: no VM; container proxy is green | VM log |

Owner decision pending (not ready work), seen in the verified live desktop screenshot:
os-release still reads "Fedora Linux 45 (KDE Plasma Desktop Edition)", so the
Welcome Center says "Welcome to Fedora Linux!", and the installer's icon is the
Fedora mark (shipped by Anaconda, not fedora-logos). Whether the remix keeps
`fedora-release-*` or switches to `generic-release`/an UshaOS identity, and how
to treat the installer icon, is a branding/trademark call for the owner.

Done items move to the commit history; this file lists only open work.
