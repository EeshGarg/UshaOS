# 0021: Restore points before every update (design)

Status: accepted, 2027-01-01 (owner: "go with your recommendations"): on by default, 10 transaction
pairs, at most 20% of the file system. Backlog 80; competitors/FEATURES.md row 1 (Linux Mint's Timeshift, openSUSE's snapper).

## Problem
`ushaos rollback` undoes UshaOS's own changes exactly, but it doesn't cover anything else. A Fedora update
or a `dnf install` that breaks the system has no undo, and Windows users expect System Restore.

## Proposal
- **Tooling:** Fedora's own `snapper` and dnf5's `actions` plugin (both in Fedora's repositories; no fork, no
  third-party repository). Each dnf transaction takes a pre and a post snapshot of the root, labelled with
  the command.
- **Setup:** every piece is a journaled file of the default-on `restore-points` feature: snapper's root
  configuration, the actions file and a small helper. On the first transaction on an installed btrfs
  system, the helper creates the `/.snapshots` subvolume. It does nothing in the live session, in the build
  chroot or off btrfs. `ushaos apply --disable restore-points` and `ushaos revert` remove the files.
  Snapshots already taken stay until deleted (`snapper delete`), because deleting them is destructive.
- **Cleanup:** keep the last 10 transaction pairs (snapper's number limit, 20 snapshots). btrfs quotas
  stay off because they slow every write. Without them snapper can't measure what its snapshots use, so
  the space guard is a free-space floor instead: cleanup also runs while less than 20% of the file system
  is free. /home is not snapshotted: user files aren't rolled back.
- **User interface:** `ushaos history` lists the restore points beside UshaOS's transactions.
  `ushaos restore <n>` undoes the changes since snapshot n (`snapper undochange`), after a plan and a
  confirmation. Booting into a snapshot from the boot menu is out of scope for now.
- **Scope:** only systems whose root is btrfs (Fedora's default). On others, say so plainly and do nothing.

## Owner questions
1. Default on, or an opt-in feature? Recommendation: default on, with the limits above.
2. Is 10 pairs and 20% of the disk right? Recommendation: yes.

## Tests (when built)
- Install test: after a `dnf install`, a pre/post pair exists. `ushaos restore` brings the package set back.
  A second plan is empty.
- `ushaos revert` removes the configuration, and the file system is left as it was.
