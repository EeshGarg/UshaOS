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
- **Setup:** on the first boot of an installed system (not the live image, not the build chroot), a one-shot
  service creates snapper's root configuration, which adds the `/.snapshots` subvolume. The service is
  journaled like the rest of UshaOS, so `ushaos revert` removes the configuration and its snapshots.
- **Cleanup:** keep the last 10 transaction pairs and never use more than 20% of the file system
  (snapper's number and space limits). /home is not snapshotted: user files aren't rolled back.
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
