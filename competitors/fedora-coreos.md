# Fedora CoreOS

Researched: 2026-12-27. Sources: coreos.github.io/ignition,
coreos.github.io/zincati, github.com/coreos/{ignition,zincati,rpm-ostree}.
docs.fedoraproject.org blocked automated fetches (Anubis), so Fedora-hosted
docs were not read. Mark every claim from a single aggregator or from memory
as UNVERIFIED. DistroWatch page hits are not market share.

1. **Name:** Fedora CoreOS (FCOS).
2. **Primary purpose:** Minimal, auto-updating host for containers and
   clusters, provisioned once at first boot.
3. **Target audience:** Operators running container fleets (UNVERIFIED
   phrasing; from memory).
4. **Architectural foundation:** Fedora packages, rpm-ostree (libostree
   image plus RPM layering), systemd, Ignition for first boot, Zincati for
   updates. Immutable `/usr`; `/etc` and `/var` writable.
5. **Defining features:** Ignition config applied on first boot only
   (disks, files, units, users). Zincati polls Cincinnati and reboots into
   new deployments. Update streams (stable/testing/next; UNVERIFIED).
6. **Killer features:**
   - Ignition declarative first-boot provisioning: **adapt**. A Server
     profile file applied once through `ushaos apply`, journaled, not a new
     engine. Do not depend on Ignition (it needs its initramfs hook).
   - Zincati periodic maintenance windows and lock-based reboot
     coordination: **adapt**. Server edition gets a reboot-window policy
     around dnf-automatic and `dnf offline-upgrade`; skip the lock manager.
   - rpm-ostree rollback of `/usr`: **reject** as implementation (UshaOS
     stays on mutable dnf); **adapt** the guarantee through journaled
     rollback.
7. **Competitive advantages:** Atomic updates with rollback; very small
   attack surface; first-party Fedora project, same repos.
8. **Technical weaknesses:** Not a general desktop; layering packages needs
   reboots; rpm-ostree itself notes focus shifting to bootc and dnf5
   (github.com/coreos/rpm-ostree); no GUI.
9. **Upstream source repositories:** https://github.com/coreos/ignition,
   https://github.com/coreos/zincati, https://github.com/coreos/rpm-ostree,
   https://github.com/coreos/fedora-coreos-config (UNVERIFIED path).
10. **Relevant source files or components:** Butane YAML schema (Butane
    transpiles to Ignition JSON), Zincati TOML config, Cincinnati graph.
11. **Licensing:** Ignition Apache-2.0; Zincati Apache-2.0; rpm-ostree
    GPLv2+, LGPLv2+, Apache-2.0 OR MIT (all from GitHub pages).
12. **Fedora compatibility:** Native, same RPMs. A mutable Fedora Server
    cannot become FCOS in place; ideas port, images do not.
13. **Integration dependencies:** None required. Optional: Butane schema
    knowledge to import users' existing configs.
14. **Resource requirements:** Unknown (not published in fetched sources).
15. **Maintenance burden for UshaOS:** Low if we adapt policy only; high if
    we embed Ignition or rpm-ostree.
16. **Relevant Usha OS editions:** server (primary); embedded.
17. **Proposed integration strategy:** Server profile = declarative file plus
    reboot-window policy. Offer a Butane-to-profile importer later (backlog).
18. **Proposed improvements:** Let a Server profile be re-applied
    idempotently (Ignition cannot re-run). Add a rollback that works after
    first boot, which FCOS only gives via image deployments.
19. **Measurable criteria for exceeding it:** Same profile applied twice gives
    an empty re-plan; rollback restores bytes; documented update window honored
    in a CI VM. FCOS-comparable boot-to-ready time: unknown until measured.
20. **Testing and regression requirements:** apply -> empty re-plan ->
    rollback test for the Server profile; live-fedora-kde style container job
    for update-window unit files; no network access at plan time.
