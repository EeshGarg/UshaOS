# UshaOS ready-work queue

The highest-priority item comes first. "Ready" means the item can be done now, under existing
authorization, without the owner. Each item names how it will be verified. The
feature scope stays frozen: the `desktop` profile only, and .LEXE stays prerequisites only.

| # | Item | State | Verified by |
|---|------|-------|-------------|
| 2 | Live crash test in the Fedora container: kill `ushaos apply` during a real dnf transaction, then roll back and compare snapshots | ready | `live-fedora-kde` CI job |
| 5 | Real multi-process lock race: two `apply` processes, exactly one proceeds | ready | test with `multiprocessing` |
| 6 | Release upgrade: fixture moves from Fedora 41 to 42; plan stays compatible; released packages are reported, never removed | ready | fixture test |
| 7 | Safety invariant property: a plan never removes a package outside `profile.remove`, and never touches a path outside the declared files | ready | property test |
| 8 | Preserve CRLF line endings in KConfig edits | ready, low | KConfig property |
| 9 | Planning performance baseline with about 3000 installed packages; fail on a 5x regression | ready | timed test |
| 11 | Full desktop VM run (`tools/vm-smoke.sh`) | blocked: no VM; container proxy is green | VM log |
| 12 | .LEXE runtime integration beyond prerequisites | blocked: needs a .LEXE version and a Fedora CI result | ADR 0003 |

Done items move to the commit history; this file lists only open work.
