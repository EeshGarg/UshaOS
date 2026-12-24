# UshaOS ready-work queue

The highest-priority item comes first. "Ready" means the item can be done now, under existing
authorization, without the owner. Each item names how it will be verified. Scope:
ADR 0007 (owner directive 2026-12-24).

| # | Item | State | Verified by |
|---|------|-------|-------------|
| 20 | Install-on-machine apps (ADR 0007): Brave Origin (`--enable brave`) and Flathub apps (`onlyoffice`, `handbrake`, `vscodium`) implemented with pinned keys; live CI steps for Brave and VSCodium | in progress (CI) | `live-fedora-kde` Brave and VSCodium steps |
| 21 | Graphics fallback: the boot menu offers "Troubleshooting --> Start UshaOS in basic graphics mode" (nomodeset; boot-menu evidence, run 51593462155). CI now boots that entry's exact command line and requires health check PASS; documented for NVIDIA in docs/iso.md | in progress (CI) | `iso` "Boot test, basic graphics mode" |
| 26 | Profile selector: `ushaos switch` done (live CI); UshaOS Setup dialog (`ushaos-setup`, kdialog: opt-in apps via apply, removals via switch, Return to plain Fedora via revert; first login on installed systems) added, logic smoke-tested with stubs | in progress (CI) | `iso` installed boot: autostart present; fixture/CLI tests for `ushaos features` |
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
