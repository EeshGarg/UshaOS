# UshaOS ready-work queue

The highest-priority item comes first. "Ready" means the item can be done now, under existing
authorization, without the owner. Each item names how it will be verified. Scope:
ADR 0007 (owner directive 2026-12-24).

| # | Item | State | Verified by |
|---|------|-------|-------------|
| 20 | Install-on-machine apps (ADR 0007): Brave Origin (`--enable brave`) and Flathub apps (`onlyoffice`, `handbrake`, `vscodium`) implemented with pinned keys; live CI steps for Brave and VSCodium | in progress (CI) | `live-fedora-kde` Brave and VSCodium steps |
| 21 | Graphics fallback: verify the ISO boot menu offers basic graphics (nomodeset) and document it for NVIDIA machines | ready | ISO grub.cfg in CI evidence |
| 22 | Usha+A, I launcher: `ushaos-ai` (config, then Brave, then default browser), KDE default shortcut `Meta+A, I` in /etc/xdg; boot test presses the keys and counts logged launches (report only, not yet a gate) | in progress (CI) | `iso` boot test "usha-key test" line |
| 23 | ISO build speedup: profile done (42.5 min; erofs packing 23m21s dominates, `docs/PARALLELISM.md`). Next: KIWI mkfs.erofs `--workers` check and measurement | ready | `iso` step timings before/after |
| 26 | Chameleon profile selector: `ushaos switch <profile>` (revert, then apply; features kept) done in the CLI; next, a Plasma Setup step after first boot that offers the profiles | ready (UI design) | fixture test; `iso` boot test for the UI |
| 27 | USHA VM (ADR 0010): feature `vm` (qemu-kvm, libvirt, virt-manager) added; next, boot a guest in CI (nested KVM) and track Karton toward stable | in progress (CI) | live apply/rollback of `vm`; guest boot |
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
