# NixOS

Researched: 2026-12-27. Sources: nixos.org/manual/nixos/stable (first 100k
characters only; the rollback and boot-entry chapters were not read),
github.com/NixOS/nix, github.com/NixOS/nixpkgs. Mark every claim from a single
aggregator or from memory as UNVERIFIED. DistroWatch page hits are not market
share.

1. **Name:** NixOS.
2. **Primary purpose:** Linux distribution configured declaratively from one
   description of the whole system (NixOS manual).
3. **Target audience:** Developers and operators who want reproducible,
   rollback-able systems (UNVERIFIED phrasing).
4. **Architectural foundation:** Nix package manager (C++, LGPL-2.1) and
   nixpkgs (140,000+ packages, MIT for the repo files) with NixOS modules in
   `nixos/`. Config in `/etc/nixos/configuration.nix`, optionally flakes
   (`nixos-generate-config --flake`).
5. **Defining features:** Whole-system declarative config; each build becomes
   a generation selectable at boot, and `nixos-rebuild` offers
   switch/test/boot (UNVERIFIED, from memory; the manual's chapters on these
   were not read); rollback via previous generation (the manual's TOC lists
   "Rolling Back Configuration Changes"); garbage collection of old
   generations ("NixOS Boot Entries" in the TOC).
6. **Killer features:**
   - Generations selectable from the boot menu: **adapt**. Boot-time rollback
     entry for UshaOS: GRUB entry that runs the journal rollback is risky;
     start with `ushaos rollback` plus a documented recovery path.
   - One declarative file describes the entire system: **adapt**. Our profile
     file is the equivalent for the managed subset; do not claim whole-system.
   - `test` activation without boot persistence: **adapt**. `apply --test`
     that reverts on reboot (stage in tmpfs/volatile where possible).
   - Reproducible builds and the Nix store: **reject** for the host; Fedora
     RPM model stays.
7. **Competitive advantages:** Strongest rollback and reproducibility story
   of the six; massive package set; one-file system description.
8. **Technical weaknesses:** Steep learning curve and a custom language;
   non-FHS layout breaks prebuilt binaries without wrappers (UNVERIFIED);
   GUI-first configuration is weak.
9. **Upstream source repositories:** https://github.com/NixOS/nix,
   https://github.com/NixOS/nixpkgs.
10. **Relevant source files or components:** `nixos/modules`, `nixos-rebuild`,
    generation symlinks under `/nix/var/nix/profiles` (UNVERIFIED path).
11. **Licensing:** Nix LGPL-2.1; nixpkgs repo MIT (packages keep their own
    licenses); patches may differ (nixpkgs page).
12. **Fedora compatibility:** The Nix package manager can be installed on
    Fedora (UNVERIFIED), but NixOS itself cannot coexist with Fedora's
    RPM-owned root. Out of scope for the base.
13. **Integration dependencies:** None for the design borrow.
14. **Resource requirements:** Unknown. Store growth with many generations is
    a known concern (UNVERIFIED); measure before comparing.
15. **Maintenance burden for UshaOS:** Low for ideas; prohibitive to embed.
16. **Relevant Usha OS editions:** absolute (primary); desktop.
17. **Proposed integration strategy:** Absolute edition: one declarative
    profile file as the single source of truth, applied through the journal,
    with a list of generations (journal entries) and rollback to any prior
    one, plus `ushaos revert` to plain Fedora.
18. **Proposed improvements:** A GUI generation browser with diffs, which
    NixOS lacks; per-generation size report.
19. **Measurable criteria for exceeding it:** Rollback to any of the last N
    journal states restores original bytes; time to roll back measured in CI;
    comparison with `nixos-rebuild` timing: unknown until measured.
20. **Testing and regression requirements:** Property test: apply sequence
    then rollback chain restores bytes; empty re-plan after each apply;
    journal retention/pruning test so old generations do not fill disk.
