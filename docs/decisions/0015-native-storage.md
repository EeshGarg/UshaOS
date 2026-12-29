# 0015: Storage management is native, composed from upstream tools

Status: accepted as direction, 2026-12-29 (owner directive supplementing
Operation Second Boot). Nothing below is implemented. Architecture:
`docs/STORAGE.md`.

## Context
The owner asks for storage management to be native to UshaOS: inventory,
space analysis, cleanup, compression, preservation and cross-device use.
Fedora and KDE already ship mature tools for much of this.

## Decision
- **Compose, do not reimplement.** UshaOS adds a thin front end and a
  `ushaos storage` subcommand (Python stdlib) over KDE Partition Manager,
  Filelight, Dolphin service menus, UDisks2, smartmontools, btrfs-progs,
  snapper, KDE Connect, Baloo and restic or borg or kopia.
- **Ownership is fixed by the owner.**
  - The compression engine (Patent Purge, an internal Usha project whose repository is private), owns compression and
    archival intelligence. UshaOS does not fork or copy it. It uses a
    versioned JSON provider interface (D-Bus later if needed).
  - MrManager owns scheduling and resource coordination. MrLAN owns machine
    connectivity and transfers. MrsKnowledge owns knowledge integration.
  - UshaOS owns native OS integration and the graphical experience.
- **The provider interface is an open dependency**: requested, not yet
  available. Without a provider, UshaOS says so and changes nothing.
- **Rules.** Every cleanup states what goes, why, and whether it can be
  restored. Portable collections use stable IDs and relative paths.
  Local-first: no account, no telemetry. Personal files never leave a
  machine without explicit consent. Root rollback stays with ADR 0011.

## Order of work
P0 (installation speed, first boot, package reliability) comes first. This
is P1 and must not delay it:
1. Provider contract sent to the provider's owner.
2. `ushaos storage` with a fake provider in tests; Dolphin service menu.
3. Portable collection identity and remap.
4. Read-only Storage Manager (drives, health, usage, links to KDE tools).
5. Filesystem compression benchmarks in disposable VMs.
6. KDE Connect verification and the MrManager/MrLAN boundary.

## Consequences
- Fewer features of our own to maintain; the graphical experience depends
  on upstream tools.
- Compression features stay unavailable until a provider exists.
- Status is reported as proposed, implemented, automated test passed, VM
  verified or human verified.
