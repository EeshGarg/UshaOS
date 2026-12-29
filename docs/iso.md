# UshaOS live ISO

Status: **development build**. It is not a release, and no ISO is published
until the release gate in ADR 0005 is met. Verification so far is in a
virtual machine only.

## What it is
A Fedora 45 KDE Plasma live image (a Fedora Remix) with the UshaOS
Chameleon `desktop` profile already applied, the UshaOS tool installed, and
the .LEXE runtime built in. It boots to a live KDE session as `liveuser`.

## Build (CI or a disposable container only)
```
docker run --rm --privileged -v /dev:/dev -v "$PWD:/src:ro" -v "$PWD/out:/out" \
  -e USHAOS_DISPOSABLE_BUILD=1 -e USHAOS_WORK=/out/work \
  registry.fedoraproject.org/fedora:45 bash /src/tools/build-iso.sh /out/iso
tools/boot-test.sh out/iso/UshaOS-desktop-live-x86_64.iso out/boot uefi
```
Outputs: the ISO, `SHA256SUMS`, `packages.txt` (every RPM in the image),
`upstream.lock.json` (exact Fedora description and .LEXE commits) and
`ushaos-commit.txt`. The descriptions and .LEXE are pinned, but Fedora's
package repositories are not: they publish updates continuously, so a later
build from the same commits can pick up newer packages. Two builds an hour
apart had identical package lists (2207 RPMs) but different ISO bytes; the
ISO is not bit-for-bit reproducible. Compare `packages.txt` to see what a
rebuild changed.

`sbom/sbom.spdx.json` in the same evidence is the image's SPDX 2.3 software
bill of materials: every package with its version, a package URL and the
license Fedora declares for it. Fedora tags that are not SPDX identifiers
(legacy names, newer identifiers) are kept as LicenseRefs whose text quotes
Fedora's tag, so nothing is guessed. The CI run checks it with the reference
validator (spdx-tools).

## Demo ISO
An `iso` run that passes every test also uploads the ISO as the artifact
`ushaos-demo-iso`, kept for 14 days (owner-approved demo, ADR 0012). It is not
a release. To run it in USHA VM on Fedora, see `README.txt` in the demo folder,
or:

    virt-install --name ushaos-demo --memory 4096 --vcpus 2 --boot uefi \
      --cdrom UshaOS-desktop-live-x86_64.iso --disk none --osinfo fedora-unknown

## Live session
- **Check it**: `journalctl -b -u ushaos-healthcheck` lists every check and a
  final `result PASS` or `FAIL`. On an installed system the checks that need
  a logged-in desktop session are reported as `skip`.
- **Chameleon**: `ushaos plan` should report no changes. On a laptop it may
  offer hardware packages (e.g. `powertop`). This is expected: the image is
  hardware-neutral.
- **Integrity**: `ushaos verify` lists packaged files that changed since they
  were installed, leaving out edited configuration, files UshaOS wrote and
  timestamp-only changes. It never repairs: `rpm -qf PATH` names the package,
  `dnf reinstall PACKAGE` restores it.
- **Priorities and limits**: `ushaos run --priority low --memory 4G --cpus 2 -- CMD`
  starts a program with a lower CPU and disk priority, a memory ceiling and
  a CPU-time cap (`--cpu-set 0-3` pins it to CPUs), as Task Manager's priority
  and affinity do. `background`, `low`, `normal` and `high` only rank your own
  programs against each other. Add `--dry-run` to see the systemd command.
- **.LEXE**: double-click a `.lexe` file, or `lexe install <file>`. A sample
  is at `/usr/share/ushaos/samples/cli-hello.lexe`. Its publisher is
  deliberately unknown (throwaway key).
- **AI assistant**: press **Usha+A**, then **I** (the Usha key is the key
  with the Windows logo). It opens Brave's AI search in Brave if Brave is
  installed, otherwise in your default browser. To use another provider, put
  `url=<address>` or `command=<program>` in `~/.config/ushaos/ai.conf`. Change
  the keys in System Settings > Shortcuts > UshaOS AI.
- **Usha+Tab** opens the Overview of all windows and desktops, as Win+Tab
  opens Task View on Windows. Alt+Tab switches windows as usual.
- **Usha+T** opens the snap layout editor: pick a preset (halves, thirds,
  grids) or draw your own. Then drag a window with Shift held to drop it into
  a zone. This is KDE's own tiling, unchanged.
- **Ctrl+Shift+Esc** opens System Monitor (processes, CPU, memory, disk and
  network history), as it opens Task Manager on Windows. Ctrl+Esc works too.
- **Devices and Drivers** (in the app menu, or `ushaos devices`): every PCI and
  Hyper-V (VMBus) device with the driver it uses, and any device without one.
- **UshaOS Setup** (in the app menu; opens once at a new user's first login
  on an installed system): tick extra apps (Brave Origin, ONLYOFFICE,
  HandBrake, VSCodium, USHA VM) or choose **Return to plain Fedora**. Unticked
  apps are removed again. Every change is journaled and can be undone.
- **Offline apps**: `ushaos-offline <program>` runs a program with no network
  access at all. The program can still use files, the display and D-Bus, so it
  can ask another program to go online for it. Per-app allow and deny lists
  are planned (ADR 0009).

## Installing
The live image includes Fedora's live installer. CI installs it unattended
to a virtual disk (`tools/install-test.sh`) and checks the installed system;
that passed in a VM. It has not been tried on physical hardware, so install
only on a machine you can wipe.

## Recovery and troubleshooting
- **Black screen or a frozen boot** (common on NVIDIA GPUs whose default
  driver, nouveau, fails): at the boot menu choose **Troubleshooting -->
  Start UshaOS in basic graphics mode**. It starts the same system with
  `nomodeset`, using the firmware's framebuffer: slower graphics, but the
  live session and the installer work, so you can install and then add the
  NVIDIA driver. CI boots this entry and requires the same health check PASS.
- Boot fails: in the boot menu choose the media test entry, to detect a bad
  download or USB write. Check the ISO against `SHA256SUMS` first.
- No graphical session: switch to a text console (Ctrl+Alt+F3), then run
  `journalctl -b -p err` and `systemctl status display-manager`.
- An UshaOS change went wrong on an installed system: `ushaos history`, then
  `ushaos rollback --yes`. An interrupted rollback can be run again.
- .LEXE handler missing: `lexe doctor`, then `lexe doctor --repair`.

## Known limitations
- VM-verified only (QEMU, UEFI and Secure Boot); no physical-hardware claims.
- Fedora's logos are replaced by `generic-logos`; the release identity
  (`/etc/os-release` still names Fedora) awaits an owner decision (release blocker).
- Disk installation and an update cycle pass in a VM; a large update set and
  physical hardware have not been verified.
