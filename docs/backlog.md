# UshaOS ready-work queue

The highest-priority item comes first. "Ready" means the item can be done now, under existing
authorization, without the owner. Each item names how it will be verified. Scope:
ADR 0007 (owner directive 2026-12-24).

| # | Item | State | Verified by |
|---|------|-------|-------------|
| 19 | `ushaos revert` back to plain Fedora: implemented; crash property test and CLI test pass locally; live revert after a real SIGKILL in `live-fedora-kde` | in progress (CI) | `live-fedora-kde` |
| 20 | Included apps (ADR 0007): Fedora packages into the desktop manifest; vendor repos/Flathub per the Sources table | ready after research | `iso` package list + health check |
| 21 | Graphics fallback: verify the ISO boot menu offers basic graphics (nomodeset) and document it for NVIDIA machines | ready | ISO grub.cfg in CI evidence |
| 22 | Usha+A, I launcher: `ushaos-ai` (config, then Brave, then default browser), KDE default shortcut `Meta+A, I` in /etc/xdg; boot test presses the keys and counts logged launches (report only, not yet a gate) | in progress (CI) | `iso` boot test "usha-key test" line |
| 23 | ISO build profile (timestamped log) then the measured speedup: RPM cache, parallel downloads, compressor threads (`docs/PARALLELISM.md`) | in progress (CI) | `iso` step timings before/after |
| 25 | zram check in the health check: added | in progress (CI) | `iso` health check |
| 26 | Chameleon profile selector (`ushaos profiles`, switch = revert + apply) | ready after 19 | fixture tests |
| 27 | USHA VM prototype (libvirt/QEMU, VMware-style layout) on an experimental branch | ready (design first) | VM boot of a guest in CI |
| 28 | Per-app network sandboxing (ADR 0009): step 1 `ushaos-offline` (bwrap --unshare-net) added with health check `offline-sandbox`; next, measure `IPAddressDeny=` on user scopes on Fedora 45 vs nftables cgroupv2 | in progress (CI) | `iso` health check `offline-sandbox` |
| 29 | Machine-tuned builds (ADR 0008): level detection done (`cpu.level.x86-64-v2..v4`); next, benchmark one Fedora library rebuilt into `glibc-hwcaps` in CI | ready (benchmark) | CI benchmark, >= 5% or drop |
| 30 | Task/device manager: Plasma System Monitor and Info Center layout | ready (research) | screenshot |
| 18 | ISO byte reproducibility, upstream share: UshaOS's own share is done (ADR 0005, two builds of one commit). The rest needs KIWI's SOURCE_DATE_EPOCH mode, which crashes on Fedora's empty live-root label (`_generate_seed_uuid`, kiwi/filesystem/base.py, KIWI 11.1.31) | blocked: upstream report needs owner approval |
| 11 | Full desktop VM run (`tools/vm-smoke.sh`) | blocked: no VM; container proxy is green | VM log |

Owner decision pending (not ready work), seen in the verified live desktop screenshot:
os-release still reads "Fedora Linux 45 (KDE Plasma Desktop Edition)", so the
Welcome Center says "Welcome to Fedora Linux!", and the installer's icon is the
Fedora mark (shipped by Anaconda, not fedora-logos). Whether the remix keeps
`fedora-release-*` or switches to `generic-release`/an UshaOS identity, and how
to treat the installer icon, is a branding/trademark call for the owner.

Done items move to the commit history; this file lists only open work.
