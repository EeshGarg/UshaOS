# 0011: Restore points wait for Fedora's snapm/boom; until then, pre-update snapshots without root rollback

Status: proposed, 2026-12-25 (research; nothing implemented)

## Context
Windows has System Restore: a restore point before each update, and undo
from the recovery menu. Fedora KDE installs on btrfs by default but takes no
snapshots. A bad update has to be repaired by hand, or the previous kernel
picked in the boot menu, which does not undo userspace. Backlog 37.

Findings, checked 2026-12-25:
- dnf5 has no snapper plugin. The dnf4 Python plugin
  (`python3-dnf-plugin-snapper`) does not load in dnf5, and snapper takes no
  pre/post snapshots under dnf5
  ([bug 2217427](https://bugzilla.redhat.com/show_bug.cgi?id=2217427)).
- The usual replacement is `libdnf5-plugin-actions`, which is in Fedora, with
  a `pre_transaction` hook that runs `snapper create -t pre`
  ([Fedora Discussion](https://discussion.fedoraproject.org/t/getting-snapper-btrfs-assistant-to-work-with-dnf5/133948)).
  A native libdnf5 snapper plugin is still a community effort.
- Fedora's own direction is
  [Changes/BtrfsWithFullSystemSnapshots](https://fedoraproject.org/wiki/Changes/BtrfsWithFullSystemSnapshots):
  snapm and boom, with a snapshot before each package operation and boot
  entries for snapshots. It missed F45 because the snapm btrfs plugin was not
  ready; the owner plans F46
  ([discussion](https://discussion.fedoraproject.org/t/change-btrfs-with-full-system-snapshots-using-snapm-and-boom-available-in-fedora-45/202542)).
- The failure to avoid: in Fedora's default layout `/boot` is a separate
  ext4 partition, outside any snapshot. Rolling `/` back restores old kernel
  modules beside a newer kernel in `/boot`. One Fedora 44 user who restored a
  root snapshot reached emergency mode
  ([report](https://discussion.fedoraproject.org/t/restoring-yesterdays-btrfs-snapshot-on-fedora-44-brought-me-to-emergency-mode/202666)).

## Decision (proposed)
1. **No root rollback of our own.** Restoring a whole root snapshot safely
   needs `/boot` kept consistent with it. That is exactly what boom adds.
   Inventing it would duplicate Fedora's work and risk the failure above.
   When snapm/boom ships in Fedora, UshaOS configures it as a profile
   feature, as it does upstream KDE features.
2. **Interim, opt-in feature `restore-points`:**
   - packages `snapper` and `libdnf5-plugin-actions`;
   - an actions file that takes read-only pre and post snapshots of `/`
     around each dnf transaction.

   What it undoes: `snapper undochange` restores files changed by an update.
   Neither it nor anything else here restores the kernel in `/boot`.
3. **Prerequisite in the apply engine.** Snapper needs a `/.snapshots`
   subvolume and a config. Creating a subvolume is a new kind of mutating
   action. Like every action, it must be journaled and reversible, with the
   apply -> empty re-plan -> rollback test. The live CI container is not on
   btrfs, so the proof needs the installed-disk test (`tools/install-test.sh`),
   which installs to btrfs.

## Acceptance
In the installed-disk test:
- an update makes a pre/post pair;
- `snapper undochange` restores a file the update changed;
- `ushaos rollback` removes the subvolume, config and packages, and the
  re-plan is empty.

## Open
- Step 3 changes `ushaos/apply.py`. It is routine engineering, but large, and
  it is worth doing only if snapm/boom slips past F46. Re-check the change's
  status when F46 is scheduled.
