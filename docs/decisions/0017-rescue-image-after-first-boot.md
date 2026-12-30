# 0017: The rescue boot entry is built after first boot, not during the install

Status: accepted, 2026-12-30 (Operation Second Boot, P0 installation speed).
Measured 2026-12-30 (1d458d9): boot loader stage 99 to 44 s; the deferred
build took 44 s and created the entry.

## Context
In timed installs the boot loader stage took 93 to 99 s. With each log line
timed (c301651), `kernel-install add` took 89 s of it. The host-only
initramfs that Anaconda builds afterwards takes 22 s, so most of those 89 s
are dracut-config-rescue's generic (non-host-only) rescue initramfs, built by
its kernel-install plugin `51-dracut-rescue.install`. That plugin builds only
when `dracut_rescue_image` is `yes` in a dracut conf.d file. It reads the
files from /etc, /usr/lib and /run in name order (a same-named /etc file
replaces the /usr/lib one), and it does nothing once a machine has a rescue
entry. Fedora keeps the rescue entry for recovery, and so do we.

## Decision
- The image ships `/etc/dracut.conf.d/90-ushaos-rescue-deferred.conf` setting
  `dracut_rescue_image="no"`. The install's `kernel-install add` therefore
  skips the rescue initramfs.
- `ushaos-rescue-image.timer` (enabled by preset, 5 minutes after boot)
  starts `ushaos-rescue-image.service`. The service runs at idle CPU and IO
  priority on installed systems that have no rescue entry yet. It runs the
  same plugin with a temporary `/run/initramfs/dracut.conf.d/91-ushaos-rescue-now.conf`
  that says `yes` and sorts after the deferral.
- The health check reports `rescue-image` as present, or as deferred while
  the timer is enabled.

## Consequences
- 55 s less install time (timed install, 1d458d9).
- Until about 5 minutes after first boot plus the build time, the machine has
  no rescue entry. The normal kernel entry and Fedora's kernel fallback (the
  previous kernel after an update) still exist.
- One generic dracut run in the background after first boot, at idle
  priority, so it should not slow the first session noticeably. Not measured.
- No change to Fedora's packages or to dracut. Removing the /etc file
  restores Fedora's behaviour.
