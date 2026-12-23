# UshaOS ready-work queue

The highest-priority item comes first. "Ready" means the item can be done now, under existing
authorization, without the owner. Each item names how it will be verified. The
feature scope stays frozen: the `desktop` profile only, and .LEXE stays prerequisites only.

| # | Item | State | Verified by |
|---|------|-------|-------------|
| 1 | Record the installed set before each package step, so a crash between dnf finishing and the journal write can still undo dependencies (ADR 0004 gap) | ready | crash-injection test with a dependency backend |
| 2 | Live crash test in the Fedora container: kill `ushaos apply` during a real dnf transaction, then roll back and compare snapshots | ready | `live-fedora-kde` CI job |
| 3 | Hardware fuzz: `capabilities()` never raises on random lspci, DMI and `/proc` input | ready | property test |
| 4 | CLI contract: exit codes 0/1/2/3/4 per error class; `--json` plan schema pinned | ready | CLI tests |
| 5 | Real multi-process lock race: two `apply` processes, exactly one proceeds | ready | test with `multiprocessing` |
| 6 | Release upgrade: fixture moves from Fedora 41 to 42; plan stays compatible; released packages are reported, never removed | ready | fixture test |
| 7 | Safety invariant property: a plan never removes a package outside `profile.remove`, and never touches a path outside the declared files | ready | property test |
| 8 | Preserve CRLF line endings in KConfig edits | ready, low | KConfig property |
| 9 | Planning performance baseline with about 3000 installed packages; fail on a 5x regression | ready | timed test |
| 10 | Operator guide: crash recovery (`ushaos rollback` resumes), "kept by dnf" meaning | ready | doc review |
| 11 | Full desktop VM run (`tools/vm-smoke.sh`) | blocked: no VM; container proxy is green | VM log |
| 12 | .LEXE runtime integration beyond prerequisites | blocked: needs a .LEXE version and a Fedora CI result | ADR 0003 |

Done items move to the commit history; this file lists only open work.
