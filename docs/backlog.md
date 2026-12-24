# UshaOS ready-work queue

The highest-priority item comes first. "Ready" means the item can be done now, under existing
authorization, without the owner. Each item names how it will be verified. Scope:
ADR 0007 (owner directive 2026-12-24).

| # | Item | State | Verified by |
|---|------|-------|-------------|
| 19 | `ushaos revert` back to plain Fedora: implemented; crash property test and CLI test pass locally; live revert after a real SIGKILL in `live-fedora-kde` | in progress (CI) | `live-fedora-kde` |
| 20 | Included apps (ADR 0007): Fedora packages into the desktop manifest; vendor repos/Flathub per the Sources table | ready after research | `iso` package list + health check |
| 21 | Graphics fallback: verify the ISO boot menu offers basic graphics (nomodeset) and document it for NVIDIA machines | ready | ISO grub.cfg in CI evidence |
| 22 | Usha+A, I launcher (`ushaos-ai`, default Brave AI, configurable) with a KDE global shortcut | ready after 20 | `iso` boot test sends the keys and checks the process |
| 23 | Parallel UEFI and Secure Boot boot tests on one runner (measured) | ready | `iso` step timings before/after |
| 24 | Read-only MCP server (`ushaos mcp`): plan, hardware, history over stdio | ready | unit test with a scripted client |
| 25 | zram check in the health check (memory compression is active) | ready | `iso` health check |
| 26 | Chameleon profile selector (`ushaos profiles`, switch = revert + apply) | ready after 19 | fixture tests |
| 27 | USHA VM prototype (libvirt/QEMU, VMware-style layout) on an experimental branch | ready (design first) | VM boot of a guest in CI |
| 28 | Per-app network sandboxing: evaluate OpenSnitch, firewalld zones, systemd-run IPAddressDeny | ready (research) | ADR + container test |
| 29 | Machine-tuned builds with generic fallback (x86-64-v3/v4 detection) | ready (research) | ADR |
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
