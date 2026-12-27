# Alpine Linux

Researched: 2026-12-27. Sources: alpinelinux.org/about, github.com/alpinelinux
(not fetched; see UNVERIFIED marks). Mark every claim from a single aggregator
or from memory as UNVERIFIED.
DistroWatch page hits are not market share.

1. **Name:** Alpine Linux.
2. **Primary purpose:** Lightweight, security-oriented general-purpose distro,
   widely used as a container base and for small routers/appliances
   (appliance use: UNVERIFIED).
3. **Target audience:** Power users who value security, simplicity and
   resource efficiency (alpinelinux.org/about).
4. **Architectural foundation:** musl libc, BusyBox, OpenRC init, apk package
   manager with split, thinned packages. Independent; not RPM or glibc.
5. **Defining features:** Container image of at most 8 MB; minimal disk
   install of about 130 MB (both stated on the About page). Diskless mode runs
   from RAM and saves config with `lbu` (UNVERIFIED; the wiki page returned
   403 and the About page does not mention it).
6. **Killer features:**
   - Tiny footprint: **reject** as a base, Fedora's glibc/systemd/dnf stack
     cannot shrink to musl without forking dnf/RPM behaviour. **Adapt** the
     idea: Minima trims package set and services on Fedora.
   - Diskless/RAM boot with explicit "save" step: **adapt**, a Minima live
     profile whose only persistent state is the journaled apply record.
   - Split packages, install only what you need: **adapt**, Minima's profile
     lists weak-dependency exclusions (`install_weak_deps=False` is plain dnf).
7. **Competitive advantages:** Smallest published footprint among general
   distros; fast boot; simple, readable config; strong container ecosystem.
8. **Technical weaknesses:** musl breaks glibc-only binaries (proprietary
   drivers, some Flatpak/Electron apps; UNVERIFIED); no KDE/GUI-first story;
   not the Fedora ecosystem.
9. **Upstream source repositories:** https://gitlab.alpinelinux.org/alpine
   (project home; UNVERIFIED path), https://github.com/alpinelinux (mirrors).
10. **Relevant source files or components:** apk-tools, OpenRC, `lbu`,
    `mkinitfs`. Only ideas are reusable; none is Fedora-compatible.
11. **Licensing:** Not stated on the About page. Individual components are
    FOSS (musl MIT, BusyBox GPL-2.0; UNVERIFIED, from memory).
12. **Fedora compatibility:** None directly. Different libc, package format
    and init. Nothing from Alpine can be installed on Fedora as-is.
13. **Integration dependencies:** None. We borrow design only.
14. **Resource requirements:** Container 8 MB, disk install about 130 MB
    (vendor-stated, not measured by us). RAM: unknown (no figure published
    on the About page).
15. **Maintenance burden for UshaOS:** Low, because we copy ideas not code.
16. **Relevant Usha OS editions:** minima (primary); embedded (secondary).
17. **Proposed integration strategy:** Study only. Define Minima as a package
    and service allow-list on Fedora, measured against Alpine's numbers.
18. **Proposed improvements:** Publish Minima's installed size and idle RAM
    next to Alpine's. Add a "what did we drop" report from the plan.
19. **Measurable criteria for exceeding it:** Not smaller than Alpine; goal is
    a Fedora-compatible system within a stated multiple of its disk size and
    boot RAM, measured in CI on the same VM. Threshold: unknown until the
    first measurement.
20. **Testing and regression requirements:** Minima plan/apply/replan/rollback
    restores original bytes; size and idle-RAM numbers recorded per release;
    glibc application smoke test still passes after trimming.
