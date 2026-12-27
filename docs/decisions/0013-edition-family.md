# 0013: The Usha OS family is one core with six edition profiles

Status: accepted as direction, 2026-12-27. The owner's Foundational Expansion
Mandate is in `docs/directives/2026-12-27-foundational-expansion.md`. Open
owner decisions are in `questions/`.

## Context
The owner asks for six editions on one authoritative core: Minima, Embedded,
Server, Usha OS (the flagship), Network and Absolute. It also asks for a
GUI-first doctrine, Usha Continuity, universal application compatibility
and a top-100 distribution audit. The mandate expands the project; it does
not restart it. Rebase/debase and every earlier requirement stay.

## What already fits
The existing Chameleon model is the edition model. No new mechanism is
needed for the first step.
- **Editions are profiles.** `manifests/profiles/*.toml` layer
  depth-first: `base` is shared, and `desktop` is the flagship today. Each
  new edition is a profile that extends `base`, so the authoritative core
  stays one file set (ADR 0007's selector, now with concrete owner
  requirements).
- **Capabilities are features and conditionals.** These are opt-in,
  journaled and reversible (`--enable`, `--disable`). They are not tied to
  an edition, so any edition can acquire a capability "where technically
  compatible", as the mandate requires.
- **Rebase/debase are `switch` and `revert`.** Changing edition is
  `ushaos switch <profile>`, and returning to plain Fedora is
  `ushaos revert`. Both are verified in live CI.
- **Absolute is a profile that enables every compatible capability.**
  Capabilities stay installed-but-inactive until used. This is the "lazy
  service activation" work: socket and D-Bus activation and systemd
  presets, all upstream.
- **GUI, CLI and API share one backend.** `ushaos` already is that
  backend (plan, apply, rollback, features, run, verify), and UshaOS Setup
  is its first GUI. New GUIs call the same commands and show them, which
  fulfils "display the equivalent terminal command".

## Constraints that still hold
- **Fedora stays the base** (CLAUDE.md: no replacement repos, no forks of
  dnf/RPM).
  - Minima is the smallest *Fedora* footprint UshaOS can make. Alpine,
    Tiny Core, Void and the others are studied for techniques, not
    rebased onto.
  - Changing the base is an owner question.
- **Images build only on CI runners**, never on the workstation (ADR 0005).
  Each edition's image is a separate CI job, built only when its inputs
  change.
- **No paid compute and no reactivation of dormant work.** Network is
  documented and architected only, as the mandate says.
- **Claims distinguish implemented, tested, experimental, planned and
  unsupported.** Benchmarks are measured, never estimated.

## Order of work
This follows the mandate's §12, adapted to what exists:
1. Architecture audit and the edition and capability model. This ADR plus
   `docs/editions.md`, with a capability matrix of verified and planned
   items per edition.
2. Profiles: `server` (Cockpit for browser administration, libvirt, Podman)
   and `minima` (no desktop, minimal services, measured idle RAM). Each
   gets live CI apply, re-plan and rollback before anything else.
3. Measured baselines: idle RAM, disk and boot time for desktop and minima,
   from the boot test (boot time is already measured).
4. Usha Continuity step 1: KDE Connect is already in Fedora KDE. Verify
   it, give it a first-run pairing entry, and document what Android and iOS
   allow.
5. A research framework for the top-100 audit (`competitors/`, one file
   per distribution, with the mandate's 20 fields). It is filled
   incrementally from primary sources.
6. macOS compatibility research: what actually runs today, with sources.
   No support claims.
7. Embedded and Network: architecture documents only, until the owner
   prioritises them.

## Consequences
- One repository, one set of tests and one release process. Editions
  cannot drift apart, because they share `base` and the planner.
- Each edition costs one CI image job. They run only when their inputs
  change, which keeps within the free runners.
