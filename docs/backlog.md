# UshaOS ready-work queue

The highest-priority item comes first. "Ready" means the item can be done now, under existing
authorization, without the owner. Each item names how it will be verified. Scope:
ADR 0007 (owner directive 2026-12-24) and `docs/roadmap.md` (Party Time 2).

| # | Item | State | Verified by |
|---|------|-------|-------------|
| 44 | `ushaos apply --confirm <minutes>`: commit-confirm from VyOS (competitors/vyos.md). A systemd timer rolls the transaction back unless `ushaos confirm` runs in time, with a GUI "Keep these changes?" countdown. For Server and Network. CLI done (63516f1); the boot health check now proves it under real systemd (live session: unconfirmed rolls back, confirmed keeps). Open: the GUI countdown | in progress | test: unconfirmed apply rolls back to the original bytes; a confirmed one stays |
| 45 | Boot health rollback for Embedded and Server, after greenboot (competitors/fedora-iot.md): required/wanted checks; N failed boots roll back the last transaction through the journal. `ushaos boot-health` and its service done (ADR 0014; fixture rollback tested). Open: the live install-test | in progress | install-test: a forced failing check rolls back on the next boot |
| 46 | Edition ISOs: built and boot-tested on the Precision worker (MrLAN ushaos-build / ushaos-boot, fresh Fedora 45 WSL2 distro per job). Minima PASS (ee23bc2) and server PASS (8f00f0a, USHA VM guest booted), both in demos. Building: network, embedded, absolute (Q1008) | in progress | serial `USHAOS-HEALTH: result PASS` plus the Usha key gate per edition |
| 47 | Mutation survivors (docs/mutation-2026-12-28.md): all 95 triaged; Linux confirmation run on the Precision found and closed one more gap (mode drift). 338 of 392 killed on Linux (86.2%); the 54 left are cosmetic, equivalent or live-only (root, uid, subprocess) | done 2026-12-28 | Linux `ushaos-linux mutate` at 35c2c62: 338 killed |
| 37 | OS restore points (ADR 0011): wait for Fedora's snapm/boom (F46). Interim opt-in `restore-points` (snapper + dnf5 actions hook) needs a journaled, reversible subvolume action in apply.py first | idle: research done, re-check snapm at F46 scheduling | installed-disk test: pre/post pair on update, `snapper undochange` restores, rollback re-plans empty |
| 40 | ARM64. The aarch64 ISO builds natively on the free `ubuntu-24.04-arm` runner and boots under TCG emulation (no KVM) to a passing health check: 13 min 31 s to the verdict, kernel-to-desktop 292 s (iso-arm64 52023884121; the x86_64-only .LEXE sample skips). The boot is now a gate, and iso-arm64 also runs weekly once on `main`. Secure Boot (AAVMF with Microsoft's keys) also passes and gates (iso-arm64 52035502686). Open: install/update test on aarch64; `rpm -Va` exceeds 300 s under TCG | in progress (CI: iso-arm64 as a gate) | iso-arm64 green with the boot step gating |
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
