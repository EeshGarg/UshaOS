# 0005: Live ISO built with Fedora's own KIWI descriptions

Status: accepted (experimental track), 2026-12-23

## Context
The owner mandate moves UshaOS from a transformation tool toward a bootable,
reproducible distribution. Fedora builds its KDE live media with KIWI from
`fedora-kiwi-descriptions`, which moved from Pagure (now a read-only snapshot)
to `forge.fedoraproject.org/releng/fedora-kiwi-descriptions`. Fedora 41, the
original target, is past end of life. The registry lists 42 to 46; the
descriptions have release branches up to `f45`.

## Decision
- **Base**: Fedora 45's `KDE-Desktop-Live` profile, used unforked from a pinned
  commit (`image/upstream.lock.json`). UshaOS adds its packages to that same
  profile rather than defining a new one: upstream `config.sh` configures the
  live session by matching profile names, and a new name (`Desktop-Live`)
  silently skipped the KDE live session setup. Upstream files are changed only
  by exact, counted edits (`tools/image.py`), so an upstream change fails the
  build loudly instead of drifting silently.
- **Configuration**: the image *is* the Chameleon `desktop` profile. It is
  applied in the build chroot through the normal journaled `ushaos apply`
  with `--no-hardware`, so build-host capabilities never enter the image. The
  image's package list is derived from the manifest, so the in-chroot plan has
  no package actions (no network dnf inside the build). A booted system's
  first `ushaos plan` must be empty; hardware-conditional packages are offered
  then.
- **Build**: `tools/build-iso.sh`, only in a disposable privileged Fedora
  container (refuses elsewhere); CI on free GitHub runners (`iso` workflow).
- **Verification**: QEMU boot under UEFI and under Secure Boot with Microsoft
  keys enrolled. The in-image `ushaos-healthcheck` reports each check
  (display manager, Plasma session, network, storage, Chameleon convergence,
  .LEXE runtime/integration/sandbox/sample) to the journal and the serial
  console. CI passes only on `result PASS`.
- **Kernel command line**: x86_64 adds `console=ttyS0,115200 console=tty0`,
  so a VM can be verified headless. The local display stays the primary console.

## Release gate (not yet met)
Owner decisions of 2026-12-26 (ADR 0012): branding is text only, and a demo
ISO may be uploaded as a 14-day CI artifact from fully passing runs. The gate
below still applies to public releases.
- Remix branding: Fedora's trademark guidelines require a remix to replace
  `fedora-logos` (e.g. with `generic-logos`) and not to present itself as
  Fedora. Logos: done; the image package list has `generic-logos` and no
  `fedora-logos`. Release identity: os-release still names Fedora (from
  `fedora-release-*`); the owner decides how the remix identifies itself.
  Until then no ISO is uploaded or published; CI keeps only checksums,
  package lists, logs and screenshots.
- Owner approval for publishing a release.
- VM verification is not physical-hardware verification.

## Verified (VM, QEMU/KVM with OVMF, 2026-12-23, commit b6e99a4)
Under both UEFI and Secure Boot with Microsoft keys, all 14 health checks
passed: display manager, Plasma session, network, live storage, Chameleon
convergence (an empty first plan), .LEXE runtime, desktop integration,
bubblewrap sandbox, and installing, diagnosing and running the signed sample.
Lesson: helpers run from systemd must live in `/usr/libexec` (SELinux
`bin_t`); scripts under `/usr/lib` are `lib_t` and failed instantly.

Visual check (commit 7eebe8d): the screenshot shows the Plasma live desktop
with panel, Welcome Center and installer icon. It also shows remaining Fedora
identity: the Welcome Center names Fedora Linux (from os-release) and the
installer icon is the Fedora mark (from Anaconda). These belong to the
owner's release-identity decision above.

## Install to disk (VM, 2026-12-24, commit fae4bf3)
An unattended Anaconda install (kickstart, `liveimg` payload = the medium's
root image, whole virtual disk, btrfs) completed. The disk then booted alone
under UEFI and its health check passed: display manager, network, btrfs root,
Chameleon convergence, .LEXE runtime and sandbox (session checks skipped
before login). Anaconda lessons: `--liveinst` silently ignores a kickstart;
cmdline mode needs a session bus and `xconfig --startxonboot`, and its final
ENTER reboots. CI (commit 608b5e4) then upgraded the installed system from
Fedora's mirrors, rebooted, and passed again. That update set was small (2
packages installed, 1 replaced) because the image was hours old; the test
always upgrades to current, so its coverage grows as the image ages.
Since 86f0cc9 the whole install and update cycle runs under Secure Boot
with Microsoft keys: the installed system boots through the shim and
signed boot loader Anaconda wrote, before and after the update.

## Reproducibility (measured 2026-12-23)
Two CI builds from identical image inputs (b6e99a4, 7eebe8d), about an hour
apart: identical `packages.txt` (2207 RPMs), different ISO SHA-256. Limits:
- Package set: pinned descriptions do not pin repository state. Fedora has no
  official dated repository snapshots for current releases, so the package
  set is reproducible only within one repository update window.
- Bytes, measured with root filesystem manifests (`image.py rootfs-diff`,
  builds e5a143e and 46d2c45, 238,319 entries): 72 content and 14 path
  differences, about 20,000 mtime-only. UshaOS's own share is fixed: the
  build transaction is named from `SOURCE_DATE_EPOCH` (the UshaOS commit
  time), and its bytecode is checked-hash. Intended: the .LEXE sample is
  signed with a fresh throwaway key each build. Upstream (Fedora/KIWI), left
  as is: machine-id-named boot entries, initramfs, rpm and dnf databases and
  logs, font and SGML caches, `etc/brlapi.key`, and file mtimes.
- Confirmed with two builds of one commit (4339857, 2026-12-24): identical
  package sets; 60 content and 8 path differences, about 20,000 mtime-only.
  The only UshaOS file left is the intended fresh-keyed .LEXE sample; the
  path differences are machine-id-named boot entries. The rest needs KIWI's
  SOURCE_DATE_EPOCH mode, which currently crashes on Fedora's description
  (unlabeled EROFS root; reported upstream as OSInside/kiwi#3175).

## Not yet verified
a large update set on an installed system, an interactive install through the
graphical installer, and physical hardware.

## Graphics fallback (verified 2026-12-24, ISO run 51604538521)
The boot menu's "Troubleshooting --> Start UshaOS in basic graphics mode"
(`nomodeset`) boots to a working desktop. The health check passes, and
Usha+A, I starts the AI launcher. This was verified in a QEMU VM with a virtio
GPU; NVIDIA hardware itself is not verified. The entry is the fallback for
machines where nouveau fails (docs/iso.md).
