# UshaOS roadmap (Party Time 2 audit, 2026-12-25)

This file is the authoritative list of UshaOS objectives. Its source is the
owner's Party Time 2 document (UshaOS section, the corporation-wide section,
and the .LEXE "Native UshaOS integration" item). `docs/backlog.md` holds the
items that are ready now, in priority order.

How the doctrine applies (ADR 0007): a feature must fix a real failure, and
proven FOSS work comes first. Where Fedora KDE already ships something
(KWin, Spectacle, Dolphin, Klipper, virt-manager), UshaOS configures and
verifies it rather than rebuilding it.

Classification:
- **implemented**: verified in CI or the VM.
- **upstream**: Fedora KDE ships it; UshaOS adds nothing yet.
- **partial**: some of it is built.
- **unverified**: built, no evidence yet.
- **missing**: nothing built.
- **blocked**: waits on something outside this repository.
- **owner**: needs an owner decision.

Evidence refers to commits and CI runs on `rapid-fire/experimental/iso`.

## Desktop experience
| Objective | State | Evidence / next step |
|---|---|---|
| Original visual identity, boot splash, login, installer branding | owner | Release identity still Fedora (backlog note); trademark call |
| First-boot configuration wizard | partial | UshaOS Setup verified (apps, revert); more pages need the identity decision |
| Unified system settings | upstream | Plasma System Settings |
| Windows-style taskbar, traditional desktop, configurable launcher | upstream | Bottom panel and launcher in every boot screenshot |
| Windows-style Win+Tab | implemented | Usha+Tab opens the Overview: screenshots in UEFI, basic graphics and Secure Boot boots (ISO 51714123120). The KWin D-Bus readback returned nothing; its error is captured from the next run |
| Advanced snapping (PowerToys-style layouts) | partially implemented | KWin's tile editor (Usha+T) has presets upstream; documented, boot check unverified until its ISO run (backlog 38). FancyZones-style extras (PlasmaZones, Magnetile) are third-party KWin scripts, not adopted |
| Tiling window management | upstream | KWin tiling; autotiling script research later |
| Per-monitor workspaces, scaling, HDR, calibration | upstream | Plasma 6; needs physical hardware to verify |
| Wallpapers, dynamic themes | upstream | Plasma |
| Clipboard history (Win+V) | upstream | Klipper, Meta+V in Plasma 6; verify in boot test later |
| Screenshots and screen recording | upstream | Spectacle |
| File manager, bulk rename, previews, desktop search | upstream | Dolphin, KRunner/Baloo |
| App-specific shortcuts | upstream | Plasma shortcuts |

## Hardware and performance
| Objective | State | Evidence / next step |
|---|---|---|
| Hardware monitoring, task manager | upstream / partial | Plasma System Monitor; backlog 30 (task side) |
| Device manager | implemented | Devices and Drivers verified in all boot modes (ISO 51692921342) |
| Memory compression, zram | implemented | zram health check in every boot; adaptive tuning only with a benchmark |
| Memory pressure management | upstream | systemd-oomd (Fedora default) |
| Resource priorities, CPU affinity per app | partially implemented | `ushaos run --priority/--memory/--cpus/--cpu-set -- CMD` starts a user scope with cgroup limits (unit-tested); the VM readback check is unverified until its ISO run (backlog 39) |
| Power monitoring, battery drain, sleep/resume diagnostics | missing | needs physical hardware; shares research with GHelper UX |
| Gaming / development performance profiles | upstream / missing | tuned-ppd upstream; UshaOS profiles after a measurement |
| Battery longevity | upstream | Plasma charge limits where the firmware supports them |
| Hardware compatibility database | missing | could collect `ushaos devices` reports (consent required) |
| Driver installation manager, NVIDIA integration | owner | NVIDIA drivers come from RPM Fusion, a third-party repository (CLAUDE.md) |
| GPU switching, hybrid graphics, AMD, Intel | upstream | switcheroo-control, Mesa |
| Graphics fallback | implemented | Basic graphics mode verified; the device report flags the GPU there |
| NPU capability discovery | unverified | `npu.present`, `npu.intel`, `npu.amd` from PCI class 12xx (unit tests; no NPU in the CI VM) |
| Firmware updates | implemented | fwupd in the image |
| Thermal and fan control | blocked | firmware-specific; GHelper UX owns the research |
| Startup optimization | missing | backlog 35: measure boot time in every boot first |
| Secure Boot regression testing | implemented | CI gate: install, update, reboot under Secure Boot |
| Physical hardware testing | blocked | no hardware in CI; G16/Bessie/Precision need owner scheduling |
| Machine-tuned builds | implemented (measured) | ADR 0008: under 2% gain for liblzma and libzstd, nothing shipped |

## Developer experience
| Objective | State | Evidence / next step |
|---|---|---|
| IDE provisioning | implemented | VSCodium feature live in CI |
| One-command compilers | implemented | gcc, g++, make in the desktop profile |
| Language runtimes | partial | current Python; others on request |
| Containers | partial | Docker engine and CLI ship; a GUI manager is missing. Podman Desktop is Flathub-only, so it needs owner approval (Flathub is approved only for the ADR 0007 apps) |
| Git, dependency resolution, build isolation | upstream / partial | git; bubblewrap; containers |
| .LEXE development tools | blocked | .LEXE owns them; UshaOS ships the runtime (ADR 0006) |
| MrManager, MrsKnowledge integration | implemented | MCP server, `tools/mrsk_guard.py`, legislature tool |

## USHA VM
| Objective | State | Evidence / next step |
|---|---|---|
| KVM/QEMU integration | implemented | `vm` feature live; guest boot under KVM in CI |
| Graphical management | upstream | virt-manager; Karton when stable (ADR 0010) |
| Snapshots, cloning, import/export, virtual networks, TPM, Secure Boot guests, USB, shared directories | upstream / unverified | virt-manager and libvirt; add CI checks one at a time |
| Simplified OS install, templates, guest drivers | missing | after Karton's status is clear |

## Operating system reliability
| Objective | State | Evidence / next step |
|---|---|---|
| Transactional, reversible UshaOS changes | implemented | journaled apply/rollback/revert, crash test |
| OS snapshots, restore points | missing (researched) | ADR 0011: dnf5 has no snapper plugin; Fedora's snapm/boom slipped to F46; whole-root rollback without /boot breaks boot, so no rollback of our own. Interim opt-in pre-update snapshots need a journaled subvolume action first |
| Graphical rollback | partial | UshaOS Setup "Return to plain Fedora" |
| System integrity verification | partially implemented | `ushaos verify` sorts `rpm -Va` into unexpected changes, edited configuration, files UshaOS wrote and timestamp-only changes (fixture-tested); the fresh-image baseline is unverified (backlog 34) |
| Boot failure recovery, safe mode | partial | basic graphics mode and Fedora's rescue entry |
| Local diagnostic collection | partial | health check, `ushaos devices` |
| Windows migration, editions, Android apps | missing | research after the above |

## Corporation-wide items that apply to UshaOS
| Objective | State | Evidence / next step |
|---|---|---|
| Report-only CI suppression | implemented | `reports/**` and `competitors/**` no longer start CI |
| Testing dependency manifest | implemented | `.mrm/testdeps.json` (valid) |
| Reproducible builds | partial | UshaOS's share done (ADR 0005); KIWI upstream issue is an owner call |
| SBOM and license inventory | partially implemented | `tools/sbom.py` writes SPDX 2.3 from KIWI's package list, checked by the reference validator; a document made from a real image's list (2319 packages) validated locally; the CI step is unverified until its first ISO run (backlog 36) |
| ARM64 Linux | missing (researched) | free arm64 runner: Fedora 45 aarch64 KIWI and boot packages install, ample disk, but no KVM, so boot tests would run under emulation (backlog 40) |
| Adversarial testing | implemented | escape test, crash test, property tests |
| Competitor research | implemented | `competitors/` |
| Adaptive multithreading | measured | erofs workers: the default already uses every CPU (PARALLELISM.md) |
| Offline operation | implemented | the live image works offline; `ushaos-offline` |

## Shared technology
- Per-app network permissions are on both the .LEXE and UshaOS lists.
  UshaOS's root-started scope helper (ADR 0009) is a mechanism .LEXE can call
  instead of building its own. Offer it through the lexe channel once the
  owner settles the polkit default.
- Hardware capability discovery (`ushaos hardware`, `ushaos devices`)
  overlaps with GHelper UX and MrLAN worker inventories. The JSON shape
  should match MrManager's `mrm-worker-caps/1` where the fields coincide.
