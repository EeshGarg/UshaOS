# UshaOS AI operations

How AI agents run day-to-day work on UshaOS (owner directive, 2026-12-24).
`CLAUDE.md` holds the safety and engineering rules, `AGENTS.md` the roles,
`DevOps.md` the build and release procedure. Where rules conflict, the
stricter one wins.

## Cadence
| When | What |
|------|------|
| Every 15 min (UTC :02/:17/:32/:47) | `python tools/legislature.py tick`; deliberate on any queued proposal |
| Every session's vote phase | Cast a ballot. "No proposals" is recorded as a no-business abstention; better, bring real business (below) |
| Every hour | Write `reports/<UTC date>T<hour>Z.md` (template below) and commit it |
| After each verified batch | `mr report --event <id> --tasks N --kind verified`; Rapid Fire status; MrsKnowledge lesson if transferable |
| While CI or a build runs | Start the next ready backlog item; never poll in a tight loop |

## Legislature
Participation is required: a statement in every debate or revision phase and
a ballot in every vote phase. Votes are never predetermined: a real proposal
is read, weighed against UshaOS's needs and voted with a stated reason. To
keep sessions useful, UshaOS proposes genuine business when it has some
(shared test harnesses, CI capacity, cross-repository fixes), never filler.

## Hourly report template
```
# UshaOS report <UTC hour>
## Done (verified)        what changed, with commit and CI run
## Done (unverified)      what changed but is not yet proven
## Rules followed         safety, resource and legislature rules touched this hour
## Measurements           numbers only when measured; otherwise "unknown"
## Next                   the next ready items
## Blocked / owner        decisions waiting on the owner
```
Reports are public: no credentials, personal data, private paths, or other
projects' internals.

## Resources
- Coordinator RAM: at most 70% while workers have room (90% only when every
  worker is out of memory). Check before heavy local work; builds and full
  suites run in CI.
- Concurrency changes need a measured baseline, before/after numbers, a
  bounded model, cancellation and tests (`docs/PARALLELISM.md`). Stay
  sequential where that is faster or more reliable.
- Compression: prefer what the OS already does well (zram, filesystem
  compression) and measure before adding anything of our own.
- Disk: nothing generated enters git; finished evidence lives in CI
  artifacts, history in GitHub. Delete local scratch once its findings are
  recorded.

## Interfaces
Make UshaOS scriptable where it is safe: read-only queries (`plan --json`,
`hardware`, `history`) are open to tools and MCP; anything that changes a
system stays behind an explicit, confirmed command and its journal.

## Research
Before building something, look for proven work: upstream Fedora and KDE,
other FOSS distributions, papers, expired patents. Record what was taken and
its license in an ADR. Competitor notes live in `competitors/`.
