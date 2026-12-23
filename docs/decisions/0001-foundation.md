# 0001 Foundation: stdlib Python, TOML manifests, journaled transactions

Date: 2026-12-23. Status: accepted (initial implementation).

## Context
UshaOS transforms traditional mutable Fedora KDE installs. It must work on a
freshly installed system, be reviewable before it changes anything, and be
reversible.

## Decisions
- **Python 3.11+ stdlib only.** `tomllib` is in the stdlib, so nothing beyond
  the interpreter is needed. Correction (2026-12-23, found by CI): dnf no
  longer guarantees Python. Fedora 41 uses dnf5 (C++), and the minimal
  container image has no `python3`. Desktop installs are expected to include it
  through other system components, but that is unverified; until a VM run
  confirms it, treat `python3` as a bootstrap prerequisite (`dnf install python3`).
- **TOML manifests with profile inheritance** (Chameleon). Unknown keys are
  errors so typos fail loudly instead of silently doing nothing.
- **Plan before apply.** Planning is pure; the plan id is a hash of the actions,
  so the same state and manifests always give the same id.
- **KDE settings at system scope (`/etc/xdg`)** with a line-preserving editor,
  not per-user files: user choices in `$HOME` keep precedence, and no
  dependency on `kwriteconfig` being present.
- **Journal plus backups per transaction**, rewritten atomically after every step,
  so a failed or interrupted run can still be rolled back.
- **Released packages are reported, not removed** on manifest upgrades; a
  package may have become user-wanted since.
- **ostree systems are refused**; image-based variants need a different design.

## Initial package selection
Only packages from Fedora's own repositories: `fwupd`, `flatpak` (base);
`kate`, `ark`, `fastfetch` (desktop); `powertop` on portable hardware. These
are placeholders that prove the pipeline, not a final curated set.

## Open
- Confirm `python3` is present on a fresh Fedora KDE install (see Python correction).
- Resolved 2026-12-23 (live Fedora 41 KDE container in CI): rollback that
  removed only the requested names left every pulled-in dependency behind.
  Each package step now records the actual RPM delta and rollback undoes
  that delta; it refuses when the package set changed since the transaction,
  because dnf would otherwise remove newer software depending on those
  libraries. The same run found dnf5 rejects `--` after the subcommand;
  package names are validated instead.
- .LEXE runtime and packaging interface: requested from the .LEXE project.
