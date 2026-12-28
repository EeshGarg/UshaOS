# 11. Blocking and risk, 2026-12-28 (Q1001–Q1010)

Answers ratified by the owner on 2026-12-28 (in the MrManager session). Guardrails in each answer still apply.

### Q1001 [blocking]
Q: The WSL service on the workstation has hung since about 04:10Z, and even `wsl -l -v` returns nothing. The server and minima ISOs are built but can't be boot-tested until it recovers. How should UshaOS recover it?
Options: a) run `wsl --shutdown` now (stops every WSL distro on the machine) / b) reboot the workstation at a time that suits you / c) leave it; edition work waits   (recommended: b)
Default if unanswered: c. UshaOS checks every 5 minutes and resumes by itself if WSL recovers.
A: (ratified 2026-12-28, owner in the MrManager session; guardrails kept) Proposed decision: Schedule workstation reboot with owner after preserving work and coordinating all sessions; reroute boot tests where possible instead of force-stopping every WSL distro. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result. Until ratified and its prerequisites satisfied, the source fallback remains: c. UshaOS checks every 5 minutes and resumes by itself if WSL recovers.

### Q1002 [blocking]
Q: Which boot test must an edition ISO pass before it goes into the demos folder?
Options: a) local UEFI boot only (`USHAOS-HEALTH: PASS` plus the Usha key gate) / b) UEFI, Secure Boot and basic-graphics boots   (recommended: a for demos; b stays required at the release gate)
Default if unanswered: a.
A: (ratified 2026-12-28, owner in the MrManager session; guardrails kept) Proposed decision: Require local UEFI, health PASS and Usha key gate for clearly marked demos; full UEFI, Secure Boot and basic-graphics acceptance for public release. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist. Until ratified and its prerequisites satisfied, the source fallback remains: a.

### Q1003 [risk]
Q: The experimental branch holds the edition profiles, tools/testcache.py, `apply --confirm` and the local build scripts, none of it in main yet. When should it be merged to main?
Options: a) now / b) after the server and minima ISOs pass their boot test / c) keep it experimental until CI can run again   (recommended: b)
Default if unanswered: no merge. Every merge needs your approval.
A: (ratified 2026-12-28, owner in the MrManager session; guardrails kept) Proposed decision: Hold merge until Server and Minima boots and rollback-specific gates pass, then submit the candidate for owner approval. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result. Until ratified and its prerequisites satisfied, the source fallback remains: no merge. Every merge needs your approval.

### Q1004 [risk]
Q: `apply --confirm` (automatic rollback unless confirmed) changes apply/rollback, and the rules require the live-fedora-kde CI job for that. With GitHub Actions off, how should it be verified?
Options: a) run the same live dnf apply, re-plan and rollback test in the local Podman VM / b) one manual CI run, billed / c) fixture tests only   (recommended: a)
Default if unanswered: a once the VM is back. Until then it is reported as unverified.
A: (ratified 2026-12-28, owner in the MrManager session; guardrails kept) Use the equivalent live Fedora KDE dnf apply, re-plan and rollback test on an authorized isolated VM rather than paying for hosted CI. Fixtures cannot alone establish that actual package-manager transactions are reversible. Capture versions, journal, interrupted apply, confirmation timeout and restoration proof. Keep the branch unverified if WSL or an approved worker cannot provide the environment. Do not merge or release rollback changes until equivalent evidence is accepted under repo policy.

### Q1005 [direction]
Q: Every edition ISO is built on Fedora's KDE live base, so Minima comes out at 3.6 GB and isn't really minimal: Fedora publishes live bases only for desktop spins. Is that acceptable?
Options: a) accept it for demos; build a text-only KIWI base for Minima, Embedded and Server later / b) build the text-only base now, before more edition builds / c) accept it permanently   (recommended: a)
Default if unanswered: a.
A: (ratified 2026-12-28, owner in the MrManager session; guardrails kept) Proposed decision: Accept KDE-based temporary demo images but build a true text-only Minima, Embedded and Server base and measure actual footprint before claiming minimal. Expose the requested action through a discoverable, visually distinct interface without removing access to advanced controls. Keep settings reversible, use a sensible initial default and preserve user overrides across updates. Test first-run, normal operation, keyboard navigation and the relevant failure or cancellation case. Link presentation to an existing tested backend so visual changes do not fork system behavior. Until ratified and its prerequisites satisfied, the source fallback remains: a.

### Q1006 [risk]
Q: The local build VM runs privileged build containers inside one long-lived VM. Under MrManager's worker protocol v1 that wouldn't qualify as a worker, because privileged jobs need a fresh VM per job. Is it acceptable for builds you approved on this machine?
Options: a) yes, until real workers exist / b) no, use a fresh VM per build (slower)   (recommended: a)
Default if unanswered: a.
A: (ratified 2026-12-28, owner in the MrManager session; guardrails kept) Proposed decision: Do not treat the privileged long-lived VM as an accepted remote worker; allow only separately scoped local isolated builds with explicit confirmation and tracked cleanup, prefer fresh per-job VM. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result. Until ratified and its prerequisites satisfied, the source fallback remains: a.

### Q1007 [direction]
Q: Each edition ISO is 3.5 to 6 GB. How many should the demos folder keep?
Options: a) the latest passing ISO per edition (about 30 GB for six) / b) every passing build / c) desktop only, the other editions on request   (recommended: a)
Default if unanswered: a. Staging folders from failed builds hold only logs and get deleted once the edition has a passing build.
A: (ratified 2026-12-28, owner in the MrManager session; guardrails kept) Proposed decision: Keep latest passing ISO per edition, about 30 GB for six, with prior known-good artifact only where space permits; never discard irreplaceable evidence. Separate a locally prepared demonstration or candidate from an externally published release. Pin the exact version and artifacts, review release contents and include any known limitations. Verify applicable acceptance gates and preserve hashes, test results and a rollback or withdrawal plan. Do not publish, sign with owner credentials or call a build stable until actual release authority and evidence exist. Until ratified and its prerequisites satisfied, the source fallback remains: a. Staging folders from failed builds hold only logs and get deleted once the edition has a passing build.

### Q1008 [direction]
Q: In what order should the remaining editions build after the boot tests? Absolute is the largest and slowest.
Options: a) absolute, network, embedded (the current queue) / b) network, embedded, absolute   (recommended: b, smaller first)
Default if unanswered: b.
A: (ratified 2026-12-28, owner in the MrManager session; guardrails kept) Proposed decision: Build Network, Embedded then Absolute after Server/Minima verification, smaller editions first. Use the exact candidate revision and reproducible environment, and keep useful approved preparation work moving while a test waits. Run heavy jobs on approved isolated workers where available, respecting the preferred 70 percent coordinator limit and hard 90 percent scheduling ceiling. Record lane-level results, the environment, skipped cases and genuine failure evidence; a partial run is not a full pass. Do not disable an existing gate, browser hold or required owner review to obtain a green result. Until ratified and its prerequisites satisfied, the source fallback remains: b.

### Q1009 [risk]
Q: Legislature ticks and hourly reports run only while a UshaOS session is open. Sessions were missed from 02:00Z to 03:45Z, and reports from 09Z to 21Z on 12-27 and from 01Z to 03Z on 12-28. How should the gaps be closed?
Options: a) a MrManager-owned scheduler for ticks and reports / b) a per-user Windows scheduled task for UshaOS / c) accept the gaps and disclose them   (recommended: a)
Default if unanswered: c. Gaps are disclosed, never backdated.
A: (ratified 2026-12-28, owner in the MrManager session; guardrails kept) Proposed decision: Use a MrManager-owned scheduler for real lifecycle heartbeats and hourly reports, but it must not fabricate votes, attendance, or work; record missing slots honestly. Keep records truthful, timestamped and tied to the exact project and evidence they describe. Record results, remaining blockers and next action; mark unavailable fields unverified rather than assuming them. Retain enough history to reproduce the decision and distinguish original records from later corrections. Keep the hourly tracking cadence and compartment policy even when there is nothing new to report. Until ratified and its prerequisites satisfied, the source fallback remains: c. Gaps are disclosed, never backdated.

### Q1010 [detail]
Q: Should answers to Q0001–Q1000 go here or in the repo's `questions/` folder?
Options: a) here / b) the repo's `questions/` folder / c) either   (recommended: c; UshaOS reads both)
Default if unanswered: c.
A: (ratified 2026-12-28, owner in the MrManager session; guardrails kept) Proposed decision: Use this consolidated register as the review master; after approval copy only UshaOS answers back to its matching IDs in the repo's authorized questions folder. Keep the decision within the stated product and repository scope. Implement the smallest maintainable change consistent with this choice, preserving existing useful behavior. Record expected behavior and verify one normal case plus a meaningful failure or edge case. If implementation reveals a conflict with a standing directive, retain safer behavior and raise the specific conflict. Until ratified and its prerequisites satisfied, the source fallback remains: c.
