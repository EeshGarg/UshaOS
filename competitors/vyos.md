# VyOS

Researched: 2026-12-27. Sources: docs.vyos.io/en/latest/cli.html,
github.com/vyos/vyos-1x. Mark every claim from a single aggregator or from
memory as UNVERIFIED. DistroWatch page hits are not market share.

1. **Name:** VyOS.
2. **Primary purpose:** Router/firewall network operating system with a
   structured CLI.
3. **Target audience:** Network engineers and service providers (UNVERIFIED
   phrasing).
4. **Architectural foundation:** Debian-based (UNVERIFIED, from memory).
   Config and op-mode commands are defined in XML, validated against RNG
   schemas at build time; conf-mode scripts (Python) render Jinja2 templates
   into service config (vyos-1x README).
5. **Defining features:** `configure` mode with `set`/`delete`; changes take
   effect only on `commit`; `commit-confirm <minutes>` reverts on its own
   unless you type `confirm` (default 10 min); `compare` against active, saved
   or revision N; `rollback N` from local history (needs reboot at time of
   the docs); `save` writes `/config/config.boot` (docs.vyos.io CLI page).
6. **Killer features:**
   - commit-confirm auto-revert: **implement**. Add `ushaos apply --confirm
     <minutes>` for Network/Server so a lockout rolls back by itself using
     the existing journal.
   - `compare` between revisions: **adapt**. UshaOS already plans before
     apply; add `ushaos diff <journal-id> <journal-id>`.
   - Declarative config to service via templates with schema validation:
     **adapt**. Validate profile schema in stdlib Python; no Jinja2.
   - Rollback needing reboot: **reject** as a model; ours is live.
7. **Competitive advantages:** Mature commit/rollback semantics for network
   state; clean separation of definition, validation and rendering; CI smoke
   tests in QEMU on a running instance.
8. **Technical weaknesses:** CLI-first, no desktop GUI; rollback needs a
   reboot; own distro, not Fedora.
9. **Upstream source repositories:** https://github.com/vyos/vyos-1x,
   https://github.com/vyos/vyos-build.
10. **Relevant source files or components:** `interface-definitions/`,
    `schema/`, `src/conf_mode`, `python/` config API, `smoketest/`.
11. **Licensing:** LGPL-2.1 plus GPL-2.0 files in vyos-1x (repo page). Note
    that the project's binary-image distribution terms were not checked.
12. **Fedora compatibility:** Code is Debian-oriented; ideas port, code does
    not drop in. Not packaged for Fedora (UNVERIFIED).
13. **Integration dependencies:** None for the ideas.
14. **Resource requirements:** Unknown (not in fetched pages).
15. **Maintenance burden for UshaOS:** Low (design copy) to very high (code
    reuse).
16. **Relevant Usha OS editions:** network (primary); server.
17. **Proposed integration strategy:** Add commit-confirm semantics to apply:
    a transient systemd timer that calls rollback unless the user confirms.
    Keep schema validation and rendering in the pure planning layer.
18. **Proposed improvements:** Confirm timer that survives a reboot; a GUI
    "Keep these changes?" countdown dialog (VyOS is CLI only).
19. **Measurable criteria for exceeding it:** Rollback without reboot;
    automatic revert within configured time plus a small margin, measured in a
    VM; unconfirmed apply leaves bytes identical to before.
20. **Testing and regression requirements:** VM test: apply a rule that cuts
    the test channel, do not confirm, verify automatic restoration; test the
    confirm path leaves changes; timer survives reboot. Fixture test for diff
    output. Disposable VM only.
