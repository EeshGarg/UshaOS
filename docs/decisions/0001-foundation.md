# 0001 Foundation: stdlib Python, TOML manifests, journaled transactions

Date: 2026-12-23. Status: accepted (initial implementation).

## Context
UshaOS transforms traditional mutable Fedora KDE installs. It must work on a
freshly installed system, be reviewable before it changes anything, and be
reversible.

## Decisions
- **Python 3.11+ stdlib only.** Fedora ships Python (dnf tooling depends on it)
  and `tomllib` is in the stdlib, so there is nothing to bootstrap.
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
- Package rollback uses `dnf remove`/`install`; dnf history transactions may be
  more faithful for dependency cleanup. Validate in a VM.
- .LEXE runtime and packaging interface: requested from the .LEXE project.
