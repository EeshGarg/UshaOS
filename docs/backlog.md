# UshaOS ready-work queue

The highest-priority item comes first. "Ready" means the item can be done now, under existing
authorization, without the owner. Each item names how it will be verified. Scope:
ADR 0007 (owner directive 2026-12-24) and `docs/roadmap.md` (Party Time 2).

| # | Item | State | Verified by |
|---|------|-------|-------------|
| 34 | `ushaos verify`: `--quick` takes 8-17 s in the VM. The overlay directory-mode defect (/usr/bin, /usr/lib 0755 over Fedora's 0555) is fixed and verified: a fresh live image went from 6 to 4 unexpected (ISO 51744506449). The 4 left: /boot/efi/EFI/{BOOT,fedora} mode, /run/plasmalogin group, /var/lib/plasmalogin mode. Now classified: permission-only changes on filesystems without Unix permissions (from the mount table) and runtime paths (/run, /dev, /tmp). /var/lib/plasmalogin stays unexpected (the display manager's own state) | in progress (CI) | `iso` health line `integrity`: every remaining unexpected entry explained |
| 37 | OS restore points (ADR 0011): wait for Fedora's snapm/boom (F46). Interim opt-in `restore-points` (snapper + dnf5 actions hook) needs a journaled, reversible subvolume action in apply.py first | idle: research done, re-check snapm at F46 scheduling | installed-disk test: pre/post pair on update, `snapper undochange` restores, rollback re-plans empty |
| 38 | Snap layouts: KWin's tile editor (Usha+T) has presets upstream; the Linux failure is discoverability (KDE bug 509225). Verified open by screenshot (ISO 51724047178, UEFI); the KWin readback now uses `activeEffects` | in progress (CI) | `iso` `usha-t test: tile editor active (1 = yes) = 1` in all boots |
| 39 | `ushaos run`: priority, memory and CPU-time limits verified in all three boots (ISO 51724047178: `67108864 50000 100000 20 nice=10`). `--cpu-set` was ignored (the cpuset controller is not delegated to user managers) and now uses `taskset` | in progress (CI) | `iso` health `run-cpuset` inside=0 |
| 40 | ARM64. Measured (arm64-probe 51724047240): the free `ubuntu-24.04-arm` runner has 4 CPUs, 15 GiB, 106 GB free disk, **no KVM**; Fedora 45 aarch64 installs KIWI 11.1.31, shim-aa64, grub2-efi-aa64, edk2-aarch64. Next: an aarch64 build job, manual trigger only (saves runner time), boot-tested under TCG emulation with a long timeout, report-only | ready | build log plus a TCG boot reaching the health check verdict, or the measured time it would need |
| 27 | USHA VM (ADR 0010): `vm` feature verified (live apply, empty re-plan, exact rollback; CI dc50da2); guest boot under the installed QEMU/KVM added to live CI (`tools/vm-guest-check.sh`); then track Karton toward stable | in progress (CI) | live CI `PASS: guest booted under kvm` |
| 28 | Per-app network sandboxing (ADR 0009): `ushaos-offline` and `ushaos-net` allow lists verified; escape through the user service manager closed and verified (ISO 51635339664). Open: portals (OpenURI) trade-off and the polkit default, both owner calls; then a desktop entry point | blocked: owner decisions | `iso` health `net-allow-list` |
| 29 | Machine-tuned builds (ADR 0008): level detection done; hwcaps mechanism verified; liblzma (+1.0%/+0.7%, twice) and libzstd (+1.2%/+1.7%) measured, dropped. Open only for a candidate with a named workload | idle (no candidate) | `bench` workflow, >= 5% or drop |
| 30 | Task/device manager: `ushaos devices` and the "Devices and Drivers" app verified (dialog opens on the live desktop in UEFI, basic graphics and Secure Boot; ISO 51670929054). Virtio devices name their function driver (virtio-pci/virtio_gpu); in basic graphics mode the GPU is flagged "no function driver" (ISO 51692921342). Task side: Ctrl+Shift+Esc opens Plasma System Monitor, checked in each boot (awaiting its ISO run); then the layout | in progress (CI) | `iso` screenshot `screen-*-devices.png` |
| 18 | ISO byte reproducibility, upstream share: UshaOS's own share is done (ADR 0005, two builds of one commit). The rest needs KIWI's SOURCE_DATE_EPOCH mode, which crashes on Fedora's empty live-root label (`_generate_seed_uuid`, kiwi/filesystem/base.py, KIWI 11.1.31) | blocked: upstream report needs owner approval |
| 11 | Full desktop VM run (`tools/vm-smoke.sh`) | blocked: no VM; container proxy is green | VM log |

Owner decision pending (not ready work), seen in the verified live desktop screenshot:
os-release still reads "Fedora Linux 45 (KDE Plasma Desktop Edition)", so the
Welcome Center says "Welcome to Fedora Linux!", and the installer's icon is the
Fedora mark (shipped by Anaconda, not fedora-logos). Whether the remix keeps
`fedora-release-*` or switches to `generic-release`/an UshaOS identity, and how
to treat the installer icon, is a branding/trademark call for the owner.

Done items move to the commit history; this file lists only open work.
