# UshaOS ready-work queue

The highest-priority item comes first. "Ready" means the item can be done now, under existing
authorization, without the owner. Each item names how it will be verified. Scope:
ADR 0007 (owner directive 2026-12-24).

| # | Item | State | Verified by |
|---|------|-------|-------------|
| 26 | Profile selector: `ushaos switch` done (live CI); UshaOS Setup dialog (`ushaos-setup`, kdialog: opt-in apps via apply, removals via switch, Return to plain Fedora via revert; first login on installed systems) added, logic smoke-tested with stubs | in progress (CI) | `iso` health checks `setup-dialog` and `setup-live-skip` |
| 27 | USHA VM (ADR 0010): `vm` feature verified (live apply, empty re-plan, exact rollback; CI dc50da2); guest boot under the installed QEMU/KVM added to live CI (`tools/vm-guest-check.sh`); then track Karton toward stable | in progress (CI) | live CI `PASS: guest booted under kvm` |
| 28 | Per-app network sandboxing (ADR 0009): step 1 `ushaos-offline` verified (health `offline-sandbox`); measured on Fedora 45: user-scope `IPAddressDeny` does not block, root-started scope does. Next, prototype the polkit-guarded scope helper and the escape test (D-Bus activation) | ready | `iso` health check, escape test |
| 29 | Machine-tuned builds (ADR 0008): level detection done; hwcaps mechanism verified; liblzma (+1.0%/+0.7%, twice) and libzstd (+1.2%/+1.7%) measured, dropped. Open only for a candidate with a named workload | idle (no candidate) | `bench` workflow, >= 5% or drop |
| 30 | Task/device manager: `ushaos devices` (PCI devices, bound driver, devices without one, with the graphics-fallback hint) added, reported in the VM health check. Next, a Plasma System Monitor page or KCM that shows it; task side: Plasma System Monitor layout | in progress (CI) | `iso` health line `devices`; screenshot |
| 18 | ISO byte reproducibility, upstream share: UshaOS's own share is done (ADR 0005, two builds of one commit). The rest needs KIWI's SOURCE_DATE_EPOCH mode, which crashes on Fedora's empty live-root label (`_generate_seed_uuid`, kiwi/filesystem/base.py, KIWI 11.1.31) | blocked: upstream report needs owner approval |
| 11 | Full desktop VM run (`tools/vm-smoke.sh`) | blocked: no VM; container proxy is green | VM log |

Owner decision pending (not ready work), seen in the verified live desktop screenshot:
os-release still reads "Fedora Linux 45 (KDE Plasma Desktop Edition)", so the
Welcome Center says "Welcome to Fedora Linux!", and the installer's icon is the
Fedora mark (shipped by Anaconda, not fedora-logos). Whether the remix keeps
`fedora-release-*` or switches to `generic-release`/an UshaOS identity, and how
to treat the installer icon, is a branding/trademark call for the owner.

Done items move to the commit history; this file lists only open work.
