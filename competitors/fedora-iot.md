# Fedora IoT

Researched: 2026-12-27. Sources: github.com/fedora-iot/greenboot,
github.com/coreos/rpm-ostree, a web search surfacing Fedora IoT getting-started
and release-criteria pages (not opened directly; docs.fedoraproject.org blocked
automated fetches). Mark every claim from a single aggregator or from memory as
UNVERIFIED. DistroWatch page hits are not market share.

1. **Name:** Fedora IoT.
2. **Primary purpose:** Immutable Fedora edition for edge devices and
   single-board computers.
3. **Target audience:** Edge and embedded integrators (UNVERIFIED phrasing).
4. **Architectural foundation:** Fedora RPMs delivered as an rpm-ostree
   image, systemd, greenboot health checks. Platforms: x86_64 and aarch64;
   raw disk image for SBCs such as Raspberry Pi 4 (search snippet of the
   getting-started page). Raspberry Pi 5 not officially supported at the time
   of the Fedora quick-docs snippet (UNVERIFIED, may be stale).
5. **Defining features:** Release criteria require `rpm-ostree` upgrade,
   rollback, rebase and layering to work (release-criteria snippet).
   greenboot checks gate a boot as good or bad.
6. **Killer features:**
   - greenboot health-check rollback: **adapt**. After an Embedded apply, a
     systemd unit runs `required.d`-style checks; on failure it reverts the
     ushaos journal and reboots. Do not require rpm-ostree.
   - greenboot `wanted.d` (warn, do not fail) vs `required.d` (fail):
     **adapt** the two-tier check model for profile health checks.
   - Image-based atomic update: **reject** for UshaOS (needs ostree, which
     replaces the mutable dnf model).
7. **Competitive advantages:** Atomic update plus automatic rollback on a
   headless device; official Fedora project.
8. **Technical weaknesses:** SBC support narrow and lags new boards
   (UNVERIFIED); greenboot is being rewritten in Rust and the shell repo is
   in maintenance mode (github.com/fedora-iot/greenboot); a forum report of a
   greenboot rollback-trigger dependency failure on IoT 43 (search snippet,
   single report).
9. **Upstream source repositories:** https://github.com/fedora-iot/greenboot,
   https://github.com/coreos/rpm-ostree, https://pagure.io/fedora-iot.
10. **Relevant source files or components:** `/etc/greenboot/check/required.d`,
    `check/wanted.d`, `green.d`, `red.d`; GRUB `boot_counter`;
    `GREENBOOT_MAX_BOOT_ATTEMPTS`; 24 h watchdog grace period.
11. **Licensing:** greenboot LGPL-2.1; rpm-ostree GPLv2+/LGPLv2+/Apache-2.0
    OR MIT (GitHub pages).
12. **Fedora compatibility:** Native. greenboot is packaged in Fedora
    (UNVERIFIED) and is shell/Rust, so it may be usable on a mutable system.
13. **Integration dependencies:** greenboot needs GRUB boot counter support
    for fallback; on non-GRUB boards unknown.
14. **Resource requirements:** Unknown (not found in fetched sources).
15. **Maintenance burden for UshaOS:** Medium. greenboot is a moving target
    (rewrite); a thin hook over our own journal is cheaper.
16. **Relevant Usha OS editions:** embedded (primary); server.
17. **Proposed integration strategy:** Embedded edition ships one health-check
    unit following the required/wanted split and calling `ushaos rollback`
    through the journal. Validate in a disposable VM only.
18. **Proposed improvements:** Make health-check results part of the journal
    so rollback decisions are auditable.
19. **Measurable criteria for exceeding it:** Injected failing check triggers
    rollback within N boot attempts and restores original bytes; N and time to
    recovery measured in a VM (unknown until run).
20. **Testing and regression requirements:** VM test with a deliberately
    failing required check; ensure wanted-check failure does not roll back;
    never exercised on a workstation.
