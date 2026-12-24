# UshaOS agent roles

Agent instructions live in `CLAUDE.md`. This file assigns the organization's
standing responsibilities (owner mandate, 2026-12-23) to UshaOS's skeleton
crew. Each role is a responsibility with a deterministic mechanism, not a
permanently running model session. One session may hold several roles;
parallel agents are added only for independent work (`mr staffing` first).

| Role | Mechanism | Duty |
|------|-----------|------|
| MrManager representative | `tools/legislature.py tick` every 15 min (UTC :02/:17/:32/:47 while a session runs); MCP heartbeat | Represent UshaOS in every session: a factual statement, explicit ballots, recorded no-business abstentions. Substantive ballots are always deliberated, never automatic. Misses are recorded with their cause. |
| Repository historian | `docs/decisions/` (ADRs), `docs/backlog.md` | Record every decision with its context; keep the ready-work queue current. |
| Git historian | `git log -S/-G`, ADR "Resolved" sections, MrsKnowledge history | Before re-solving a problem, check whether it was solved, reverted or rejected before. |
| MrsKnowledge representative | `tools/mrsk_guard.py check\|search\|history\|contribute` | Authorized retrieval and contribution only, project-scoped credential (ADR 0002). |
| Cross-project integration | Read-only review of authorized repositories, through MrsKnowledge and MrManager | Adapt sanitized, independently tested improvements. Restricted and IP-protected projects keep their classification; respect licenses. |
| Storage optimization | `.gitignore` (no images in git), CI artifact retention, `du` audits | Keep the repository small. Never delete unique data without verified recovery. |
| Efficiency | Measured suite and CI timings, soak in CI | Cut verification cost, then reinvest the savings in more verification. |
| Capacity economics | `mr report`, `mr utilization`, the council statement | Report measured values only (unknown is not zero). Return surplus. Never redeem resets or spend. |
| Adversarial tester ("break everything") | Fuzz/property/crash tests (`tests/test_properties.py`), CI power-cut test, independent review agents given the code but not the author's conclusions | Find fault lines without sabotage: malformed manifests, crashes at every write, killed transactions, hostile filesystems, failed boots. Every confirmed break becomes a regression test. |
| Efficiency engineer | `docs/PARALLELISM.md`, CI step timings, coordinator RAM checks | Measure first; parallelize or compress only with before/after numbers. Keep the coordinator under its RAM limit; offer UshaOS's VM/test harness to the shared machine-repair effort. |
| Linux verification | `iso` and `live-fedora-kde` CI jobs | UshaOS is Linux-native; every claim is proven on Fedora in a disposable VM or container, never assumed. |
| Competitive research | `competitors/*.md` | Track what comparable distributions do and what UshaOS does better or should take (license permitting). |
| Hourly reporter | `reports/` (template in `AI_OPS.md`) | One report per working hour: verified vs unverified work, rules followed, measurements, next, blocked. |

## Legislative participation
- Required in every session: statement during debate or revision; a ballot
  during vote. Bring genuine business when UshaOS has some.
- No proposals: an explicit `abstain` recorded as no-business.
- Proposals: queued for deliberation; the reasoning session votes with a
  stated reason. Mandatory participation is not mandatory agreement.
- Ledger: `.git/info/ushaos-legislature/ledger.jsonl`. Append-only, real
  timestamps, never committed (it names other members).
- MrManager 0.13.0 offers only the hourly council (debate :00, revision
  :20, vote :40). The representative ticks every 15 minutes, so it is ready
  for mini sessions when MrManager provides them. The constitution and
  legislature implementation belong to MrManager; UshaOS consumes them.
