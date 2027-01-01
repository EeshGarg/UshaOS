# Install performance (backlog 56)

Researched 2026-12-29. Targets: complete desktop install under 10 min (stretch
6 min) on a modern SSD; under 30 s from boot to usable desktop; no network.
Every saving below is an **estimate**. No optimization has been tried.


## Measured baseline (2026-12-29)

First timed unattended install: Desktop ISO at 577170b, `ushaos-install` on the
fleet worker (QEMU/KVM, 4 vCPU, 6 GB, qcow2 disk, UEFI Secure Boot; the worker
was otherwise idle but this is one run, not a benchmark).

| Stage | Seconds |
|---|---|
| Live boot to health check | 181 |
| Anaconda, start to "Complete!" | **685** (11.4 min) |
| - storage (partition, mkfs) | 10 |
| - copy the system (rsync of the live root) | **524** (77%): 16.0 GB, 261,508 files, ~30 MB/s |
| - boot loader | 95 |
| - initramfs | 35 |
| - everything else | ~21 |
| Live kernel to desktop | 42.4 |

Critical path: the copy. Its size is the first lever: ROCm and Ollama's ROCm
backend were 5.8 GB of the 16.4 GB installed (ADR 0016 removes them from the
image except on AMD GPUs). Its speed is the second: 30 MB/s suggests the
EROFS lzma decompression, to be tested by the zstd candidate below. The boot
loader's 95 s is the third and is not yet explained (program.log, now
streamed, names its commands).

### Second measurement: ROCm out of the image (4cf7e00, ADR 0016)

Same worker, same settings, one run each. Guest clock, Anaconda progress lines.

| Stage | 577170b (s) | 4cf7e00 (s) | Change |
|---|---|---|---|
| Live boot to health check | 181 | 176 | |
| Anaconda, start to "Complete!" | 685 | **484** (host clock 501) | -29% |
| - copy the system | 524 | **327** | -38% |
| - boot loader | 95 | 99 | unchanged |
| - initramfs | 35 | 37 | unchanged |
| Installed boot to health check | unknown | 76 | |
| ISO start to installed system healthy | unknown | 791 (13.2 min) | |
| Installed kernel to desktop | unknown | 7.3 | |

The installed system passed every health check. The job itself reported
failure (exit 127) only because the stage report used awk, which the worker's
job container lacks; the report is now a shell loop. The copy is now about 40%
of the 10-minute target. Next lever: the boot loader stage. No command appears
for it in program.log, so the next run also streams storage.log, where
Anaconda's boot loader module logs. After that, one variable at a time: EROFS
compression (`EROFS_COMPRESSION` in tools/image.py).

A repeat of the same ISO with the fixed harness (806aef9) passed with exit 0
and agreed within 1%: Anaconda 496 s host clock, ISO start to healthy
installed system 785 s. The boot loader stage ran, in order: the rescue image
task (machine-id setup, then dracut-config-rescue's script, whose output is
not logged), `kernel-install add`, `grub2-mkconfig` three times, and
`efibootmgr`. The console copy of the logs carries no times, so the next run
stamps each line (c301651); the generic rescue initramfs is the main suspect.

### Third measurement: lz4hc EROFS (3431ebd, c301651), rejected

Only the live root's compression changed (lzma level 6 to lz4hc level 12);
the harness also stamped each streamed log line (2,844 lines, negligible).

| | 4cf7e00 (lzma) | c301651 (lz4hc) |
|---|---|---|
| ISO size | 4.05 GB | 5.28 GB (+30%) |
| Copy the system | 327 s | **609 s** (1.9x slower) |
| Anaconda | 484 s | 766 s (host clock 776) |

The switch is back to Fedora's lzma (None). Why lz4hc was slower is not
known: a later run (fifth measurement) rules out the install medium as the
limit, which was the first explanation given here.

Boot loader stage, now timed per line: `kernel-install add` takes 89 s of its
~93 s. The explicit host-only `dracut -f` that follows takes 22 s, so most of
those 89 s are the generic rescue initramfs (dracut-config-rescue). Backlog 59
moves it off the critical path.

### Fourth measurement: rescue entry after first boot (1d458d9, ADR 0017)

| Stage | 4cf7e00 (s) | 1d458d9 (s) |
|---|---|---|
| Copy the system | 327 | 325 |
| Boot loader | 99 | **44** |
| Initramfs | 37 | 35 |
| Anaconda (guest clock) | 484 | **425** |
| ISO start to healthy installed system | 785 to 791 | **720** (12.0 min) |

The installed system started without a rescue entry; its service built one in
44 s (idle priority). The 44 s left in the boot loader stage are mostly
kernel-install's own host-only initramfs (39 s), which Anaconda's
"Generating initramfs" step then builds again (35 s). Skipping one of the two
would have to apply to the install only, because kernel updates rely on
kernel-install's build; not done.

### Fifth measurement: virtio-scsi install medium (1d458d9 ISO, a90d0b7)

Same ISO as the fourth measurement; only the virtual drive changed (SATA DVD
to virtio-scsi). Copy 344 s (was 325), Anaconda 445 s guest clock (was 425),
ISO start to healthy installed system 745 s (was 720). Within run-to-run
noise or slightly worse: the medium does not bound the copy. The test keeps
the SATA drive as its default; `USHAOS_INSTALL_MEDIUM=virtio` selects the
other. Remaining suspects for the copy's ~30 MB/s: rsync's per-file cost
(261,508 files with SELinux labels), writes to the qcow2 disk, the worker's
own storage. Not measured.

### Sixth measurement: raw target disk (1d458d9 ISO, 76cf50a)

Same ISO again; only the target disk changed (qcow2 to a sparse raw file,
`USHAOS_INSTALL_DISK=raw`). Copy 345 s (qcow2: 325), Anaconda 466 s host
clock, ISO start to healthy installed system 750 s (qcow2: 720). No faster:
qcow2 does not bound the copy either. Left: rsync's per-file cost and the
worker's own storage; neither measured. The test keeps qcow2 as its default.

### Seventh measurement: the copy taken apart (1d458d9 ISO, e3a41f3)

`USHAOS_INSTALL_BENCH=copy` times the copy's parts in the live session, no
install, caches dropped before each. Payload: 189,959 regular files,
9.91 GB (9,914,822,838 bytes).

| Step | Seconds | Rate |
|---|---|---|
| Read every file, write nothing | 256 | 39 MB/s |
| Anaconda's rsync onto Btrfs zstd:1 | 308 | 32 MB/s |
| tar (no ACLs or xattrs) onto Btrfs zstd:1 | 293 | 34 MB/s |

Reading the payload alone is 83% of the copy. rsync's per-file work and
the SELinux labels cost about 15 s over tar; writing and zstd on the target
cost about 40-50 s. So the copy is bound by reading the source image:
the medium (ruled out as the drive type, not as the backing file's
throughput) or decompressing it. Next: time a plain sequential read of
the image file, which separates the two.

### Eighth measurement: decompression is the bound (34cfd1d, same image inputs as 1d458d9)

`USHAOS_INSTALL_BENCH=read`, a fresh Desktop build (nothing under `image/`,
`ushaos/` or the build tools changed since 1d458d9), caches dropped before each:

| Step | Seconds |
|---|---|
| Read the 4.06 GB image file sequentially (the medium, no decompression) | 9 |
| Read every file, one reader (as rsync does) | 251 |
| Read every file, 4 readers | 96 |

The medium delivers ~450 MB/s, so it is not the bound. Reading the files
costs 251 s with one reader and 96 s with four: the copy is bound by
decompressing the image's `lzma,level=6` on one CPU, which rsync's single
reader imposes. Two directions, not yet tried:

1. A faster-decompressing EROFS algorithm. zstd decompresses several times
   faster than LZMA at a similar ratio (kernel support since 6.10; F45
   ships 7.3). The lz4hc result (slower) conflicts with this reasoning and
   its cause is still unknown; this benchmark, run on an lz4hc build, would
   explain it.
2. Parallel decompression ahead of rsync: a prefetcher reading files in
   rsync's order with several readers, so rsync reads from cache. Saving
   up to ~150 s; needs care with the VM's memory (9.9 GB payload, 6 GB RAM).

### Ninth measurement: zstd EROFS, and prefetch (2027-01-01)

Both tried. Same benchmark, caches dropped before each step:

| Image | Medium, sequential | Files, 1 reader | Files, 4 readers | Live kernel to desktop |
|---|---|---|---|---|
| LZMA (`lzma,level=6`, 34cfd1d) | 9 s | 251 s | 96 s | 36.9 s |
| zstd (`zstd,level=3`, caab4d7 build) | 9 s | **59 s** | 34 s | **27.9 s** |

zstd decompresses the payload 4.3x faster with one reader, and the live
session reaches its desktop 9 s sooner. The zstd image booted with every
health check passing in all three modes (UEFI 27.9 s, Secure Boot 29.5 s,
basic graphics 12.9 s). Timed install (4ec12a9, same VM): copy 101 s (was
325), Anaconda 216 s (was 441), ISO start to healthy installed system 474 s
(was 720); installed system PASS, rescue entry deferred then built. ISO
4.71 GB (was 4.06). Adopted as ADR 0018.

Prefetch (LZMA image, 15ad6ad): 4 readers in sorted order finished in
120 s, but rsync still took 313 s (308 s without). It gains nothing: rsync
walks its own order, and with 6 GB of RAM against a 9.9 GB payload the
prefetched pages are evicted before rsync reaches them. Dropped; zstd
removes the bound instead.

## 1. What we know (first human boot)

Sources: [record](history/first-human-boot-2026-12-29/FIRST-HUMAN-BOOT.md),
[timeline](history/first-human-boot-2026-12-29/TIMELINE.md),
[recording index](history/first-human-boot-2026-12-29/RECORDING-INDEX.md).

- The ISO was the **Server** edition (5.98 GB, KDE live base), not Desktop.
- Hyper-V Gen 2, 4 vCPU, 6 GB; the host CPU was about 3/4 busy. Not a benchmark.
- 02:37:16 VM start. By about 02:42 the install was writing to disk.
- 02:58:02: file copy done, "Installing boot loader".
- 03:03:42: "Successfully installed" first seen. **So boot loader plus system
  configuration took about 5.5 min** (possibly slightly more or less: the end
  is the first sighting).
- 03:04:43 restart; first-time setup about 03:05; sign-in about 03:07.
- Unknown: copy duration, per-task times, whether the default "Test this
  media" boot entry was used.

## 2. What a Fedora live install does

Anaconda 45.30 ([source tag](https://github.com/rhinstaller/anaconda/tree/anaconda-45.30));
task order is in
[boss/installation.py](https://github.com/rhinstaller/anaconda/blob/anaconda-45.30/pyanaconda/modules/boss/installation.py).

0. **Live boot.** The default entry checks the whole medium first
   (`mediacheck="true"` in Fedora's KIWI descriptions; the first boot record
   names it as the default).
1. **Storage.** Fedora's default is Btrfs with `zstd:1`
   ([fedora.conf](https://github.com/rhinstaller/anaconda/blob/anaconda-45.30/data/profile.d/fedora.conf)).
2. **Copy**
   ([installation.py](https://github.com/rhinstaller/anaconda/blob/anaconda-45.30/pyanaconda/modules/payloads/payload/live_image/installation.py)):
   `sync`, then one `rsync -pogAXtlHrDx --no-inc-recursive` of the mounted
   image, **file by file**, including ACLs and xattrs (so SELinux labels).
   `/boot/efi` and a few KIWI-affected directories are copied separately.
   The source is EROFS compressed with `lzma,level=6`
   ([liveinstall.xml](https://forge.fedoraproject.org/releng/fedora-kiwi-descriptions/src/branch/f45/components/liveinstall.xml));
   the target recompresses with zstd.
   **No dnf or RPM transaction runs**; the RPM database is copied as files.
   Only the DNF payload requests a Flatpak side payload.
3. **Boot loader**
   ([utils.py](https://github.com/rhinstaller/anaconda/blob/anaconda-45.30/pyanaconda/modules/storage/bootloader/utils.py)):
   new machine-id, `kernel-install add` for each kernel, `grub2-mkconfig`,
   then boot loader installation. Per upstream dracut,
   `kernel-install add` builds an initramfs
   ([50-dracut.install](https://github.com/dracut-ng/dracut-ng/blob/main/install.d/50-dracut.install))
   and, with `dracut-config-rescue` (in our package list), a second, **generic
   (not host-only) rescue initramfs**
   ([51-dracut-rescue.install](https://github.com/dracut-ng/dracut-ng/blob/main/install.d/51-dracut-rescue.install),
   [rescue config](https://github.com/dracut-ng/dracut-ng/blob/main/dracut.conf.d/rescue/10-rescue.conf)).
4. **Configuration.** Users, services and so on, then "Generating initramfs":
   `depmod` and `dracut -f` for each kernel, **rebuilding the host-only
   initramfs that step 3 appears to have just built**. This is inferred from
   source (upstream dracut main, not Fedora's 111 package); confirm in
   `program.log`.
5. **Finish.** `%post` scripts, log copy, then
   [`restorecon -ir`](https://github.com/rhinstaller/anaconda/blob/anaconda-45.30/pyanaconda/core/util.py)
   on `/etc`, `/usr/lib`, `/usr/lib64`, `/var/lib` and other listed paths.
   This is not a full relabel, and no first-boot autorelabel is scheduled here.
6. **First boot.** Since Fedora 44, KDE creates the user in Plasma Setup at
   first boot, not in Anaconda
   ([change](https://fedoraproject.org/wiki/Changes/Unified_KDE_OOBE)).

**Web UI versus cmdline.** Both use the same back-end task queue. The
[KDE profile](https://github.com/rhinstaller/anaconda/blob/anaconda-45.30/data/profile.d/fedora-kde.conf)
runs the web UI in `slitherer`, a browser that competes for RAM and CPU (cost
unknown), and hides the account, date/time and network pages. Our test uses the
`liveimg` payload; the GUI's live payload reuses the same rsync task. The test
also adds a user, disables SELinux enforcement and adds a serial console.

### Other installers

- **Ubuntu (subiquity/curtin):** mounts squashfs layers and also copies with
  [`rsync -aXHAS`](https://github.com/canonical/curtin/blob/master/curtin/commands/extract.py).
- **Linux Mint:** also
  [rsync from the mounted squashfs](https://github.com/linuxmint/live-installer/blob/master/usr/lib/live-installer/installer.py).
- **Speed:** no current same-hardware comparison was found. The one number:
  a draft Anaconda patch using parallel `unsquashfs` cut a Fedora 32 VM install
  from
  [284 s to 150 s](https://github.com/rhinstaller/anaconda/pull/2292)
  (author's own test; never merged).
- **EROFS:** Fedora 42 adopted it on build time and size; the
  [change page](https://fedoraproject.org/wiki/Changes/EROFSforLiveMedia)
  gives no read or install speed.

## 3. Candidates, ranked by expected saving per effort

Savings are estimates for a fast machine; a loaded VM may gain more. Ranking is
provisional until section 4 produces a baseline.

| # | Candidate | Saving (estimate) | Effort | Risk |
|---|---|---|---|---|
| 1 | Faster EROFS compression | 0.5-3 min copy; faster live boot | Low | Larger ISO |
| 2 | Build the host-only initramfs once | 20-90 s | Low-medium | Unbootable system if wrong |
| 3 | Do not media-check by default | 15-90 s before install | Low | Bad media found later |
| 4 | Rescue initramfs deferred | 30-120 s | Medium | Weaker recovery until built |
| 5 | Smaller installed image | proportional to bytes and files removed | Medium | Missing hardware support |
| 6 | Image-based deployment | 1-5 min | High | High |

1. **Compression.** Change `lzma,level=6` to zstd (EROFS
   [supports it](https://github.com/torvalds/linux/blob/master/Documentation/filesystems/erofs.rst))
   through one counted edit in `tools/image.py`, with an ADR. Compare LZ4HC as a
   second point. Integrity and recovery are unaffected; confirm the F45 kernel
   and KIWI accept it. Measure: copy stage, live boot, ISO size. If copy time is
   not decompression-bound (small files, target writes), the gain may be nil.
2. **Single initramfs build.** The clean fix is upstream in Anaconda. A local
   workaround must not also disable the rescue image, and an Anaconda fork is a
   large maintenance cost. Integrity: `/etc/crypttab`, RAID and similar must be
   written before whichever build remains. Measure: `dracut` command times; boot
   test plain, encrypted and Secure Boot.
3. **Media check.** Make "Start UshaOS" the default and keep the test entry.
   This removes an integrity check for people who never choose it, so it is an
   owner decision. Measure: live boot time with each entry.
4. **Rescue initramfs.** Generate it on the first successful boot at idle
   priority, not during install. Do not simply drop it: it is the fallback when
   the host-only initramfs cannot boot changed hardware. Needs a test that it
   exists and boots. Measure: its `dracut` time.
5. **Image size.** Audit the largest directories and packages per edition.
   Keep firmware needed for offline installs and the graphics fallback.
6. **Image-based deployment.** Writing a prebuilt filesystem (for example
   systemd-repart
   [`CopyBlocks=`](https://www.freedesktop.org/software/systemd/man/latest/repart.d.html#CopyBlocks=))
   or an ostree/bootc image avoids most per-file work. It needs new handling of
   resize, filesystem UUIDs, encryption, dual boot, Secure Boot and recovery,
   and departs from stock Fedora installation. Revisit only if candidates 1-5
   miss the target. Parallel extraction is a cheaper variant, but
   [`fsck.erofs` extraction does not restore xattrs](https://kernel.org/pub/scm/linux/kernel/git/xiang/erofs-utils.git/tree/README)
   according to its README, which would lose SELinux labels.

**Not worth pursuing now**

- **Skipping SELinux relabel.** Only a targeted `restorecon` runs, and it
  protects labels on files written during install. Measure it first.
- **Network.** `liveimg file://` needs no downloads. No saving expected; prove
  it by running the install VM with `-netdev user,restrict=on` and removing
  `network --activate`.
- **Deferring first-boot work.** Restart to first-time setup was about 1 minute
  in the human boot. Measure `systemd-analyze blame` before acting on the 30 s
  target; installed boot time on reference hardware is unknown.

## 4. Measurement plan

1. Run `tools/install-test.sh` unchanged, three times per ISO, on one idle KVM
   host with SSD storage. Record median and range from `INSTALL-TIMING`.
2. Add `/tmp/program.log` to the serial `tail` (small change, not made). It
   records the commands Anaconda runs, so `rsync`, `kernel-install`, `dracut`,
   `grub2-mkconfig` and `restorecon` can be timed separately. Confirm the
   number of `dracut` runs.
3. Run stock Fedora 45 KDE through the same script as the control (its health
   checks and markers will need adapting).
4. Record ISO size, installed bytes and file count.
5. Change one variable at a time. Keep a change only if the installed system
   still passes health, update and boot-health rollback checks.
6. Time one human web-UI install on the same host: firmware to "Successfully
   installed" to usable desktop. The script's total excludes clicking,
   Plasma Setup and the web UI browser, and it boots from an emulated optical
   drive, which differs from a USB stick.
