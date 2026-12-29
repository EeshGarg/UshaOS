# Owner directive, 2026-12-29: native storage (supplement to Operation Second Boot)

Summarized, not verbatim: the full text includes personal data figures and
machine details that stay out of this public repository.

Make storage, compute, organization, preservation, retrieval and
interoperability native to UshaOS, across the user's lifetime. Areas: a Usha
Storage Manager built on KDE and Linux tools; native integration of the Usha compression engine, Patent Purge
(Dolphin actions: estimate, compress losslessly, verify, restore, find
duplicates); transparent filesystem compression with per-edition policies;
open, offline-recoverable archives browsable in Dolphin; format-aware handling;
local-first universal search (works without AI, nothing uploaded without
opt-in); a digital timeline; Usha Continuity starting from KDE Connect;
distributed computing and resource modes through MrManager and MrLAN; portable
collections with no hard-coded absolute paths; graphical backup and recovery
that never removes intentional redundancy; application reconstruction and
migration; edition-specific scope.

Ownership: The compression engine owns compression and archival intelligence, MrManager
scheduling and resources, MrLAN connectivity and transfers, MrsKnowledge
knowledge integration, UshaOS OS integration and the graphical experience.
Versioned interfaces; no duplicated engines.

Priorities: P0 Operation Second Boot stays first and must not be delayed. P1 in
parallel: Storage Manager architecture, the compression engine interface specification,
Dolphin context menu prototype, compression benchmarks, hardware discovery,
portable paths, MrManager integration specification, KDE Connect evaluation,
storage visualization. P2 and P3 follow foundation validation. Twelve
acceptance demonstrations use synthetic data in disposable environments;
mockups are never described as working features.

Decision and order: ADR 0015. Architecture: `docs/STORAGE.md`.
