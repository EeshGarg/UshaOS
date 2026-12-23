# 0004: Verification depth: properties, fuzzing, crash injection

Status: accepted, 2026-12-23

## Context
The Rapid Fire productive-utilization mandate asks for aggressive, non-redundant
verification. The existing example-based tests proved the main path but not
what holds for *all* inputs. A first property and fuzz pass found nine
defects that every existing test missed.

## Decision
- Stdlib-only, seeded generators in `tests/test_properties.py` (no Hypothesis:
  the suite must run on a stock Fedora). `USHAOS_PROP_SEED` and
  `USHAOS_PROP_SCALE` reproduce or extend a run. A daily `soak` workflow runs
  20x the cases with a fresh, printed seed.
- Invariants tested:
  - KConfig: every accepted setting reads back exactly, edits are idempotent,
    and unrelated lines and keys are untouched.
  - Manifests: any input either loads or raises `ManifestError`. An accepted,
    compatible manifest applies, then re-plans empty, then rolls back to the
    exact original tree.
  - Crashes: a simulated process death at every durable write, including a
    torn write that leaves a temp file behind, still rolls back exactly. So
    does a crash at every write during rollback itself, once resumed.
- Hardening adopted from the findings:
  - Manifests are type-checked per table. TOML errors become manifest errors.
    Modes must be octal. File paths must be normalized and absolute.
    `/var/lib/ushaos` is reserved. A declared file may not be inside another
    declared file. KDE file names must be plain tokens (a 20x soak found a trailing-space name).
  - KConfig groups, keys and values that could not be read back are rejected
    at load. KDE booleans are written `true`/`false`.
  - The planner refuses symlinked targets, non-regular files and non-directory
    parents. Rollback could not restore these exactly.
  - Rollback marks `rolling-back` first. An interrupted rollback can be
    re-run: every undo step is idempotent. It removes temp files left by a
    torn write and any directories apply created that are now empty.

## Known gaps (backlog)
- Resolved: package steps now journal the installed set before dnf runs. If
  dnf finished but the delta was never recorded, rollback derives the delta
  and prints it. Manual package changes made after such a crash would be
  included; the printout makes them visible.
- Resolved: an rpm transaction killed halfway (a prefix installed, often
  dependencies without the requested name) is undone completely: the delta is
  always derived from the journaled set. A property test kills the fixture
  dnf after every prefix; CI SIGKILLs a real dnf transaction
  (`tools/crash-smoke.sh`).
- Resolved: KConfig edits keep a file's CRLF line endings.
