# UshaOS handoff, 2027-01-01 (new chats start 19:00 America/Detroit)

Read first: `CLAUDE.md`, `AGENTS.md`, `AI_OPS.md`, `DevOps.md`, `docs/backlog.md`, the last
report in `reports/`.

## State
- `main` holds every branch with real work (3e1fc2c, then the commits after it).
  - The Rapid Auto VPN branch is merged; its ADR is 0023.
  - The old worktree branch's work was already on main (2238655).
- Work continues on `rapid-fire/experimental/iso`, pushed to both it and `main`. The owner
  authorised saving branches onto main on 2027-01-01.
- The Linux full suite on the MrLAN worker passed: 214 OK at 3e1fc2c.
- Third Boot image (built from e40771c):
  - All three live boots passed: UEFI, Secure Boot and basic graphics.
  - The installed system passed: UshaOS identity and boot entries, Usha VM on the system
    and session connections, Flatpak icons, and the defaults on.
  - A new user gets the text-only Start button, a fixed panel and Usha+A, I.
  - Usha+Up and Usha+Shift+Up maximize, with the geometry read back. The verdict parser
    fix (1c8f834) still needs one install run to confirm it.
- Install time: 750–780 s against a 600 s target.
  - The remaining lever is VSCodium as an RPM from its signed repository. That drops
    org.freedesktop.Sdk, about 37k files. Recommended, not done.

## Repositories that live here (gitignored, own remotes)
- `lexe/`: .LEXE. Sync it with `sh tools/sync-repos.sh lexe`, fast-forward only.
  - Its session is closing, so UshaOS owns its open work.
  - It has no HANDOFF.md. Its unmerged remote branches need triage: merge the ones with
    real work into its main (tests first), and delete nothing.
  - Then update the pin in `image/upstream.lock.json`.
  - Never use or ship .LEXE signing keys (CLAUDE.md).
- `patentpurge/`: Patent Purge folds in once PP finishes its own work. Run
  `sh tools/sync-repos.sh patentpurge` then.
  - The repository is private: nothing of it goes into UshaOS's public history.

## Open work, in order
1. Remove the AI co-author trailer from published history (owner directive 2027-01-01).
   - Back up a mirror first, change messages only, and check the trees are identical.
   - Push with `--force-with-lease`, UshaOS and UshaOS-ravpn alike (one repository).
   - Publish the old-to-new commit map, so the ids cited in reports and ADRs still resolve.
   - The `commit-msg` hook blocks new trailers.
2. Triage and merge the .LEXE branches (above).
3. VSCodium as an RPM; rebuild; timed install (the target is under 600 s).
4. Live `ushaos desktop gnome` switch test in a VM; restore points on an installed system
   (backlog 80); a Check this PC screenshot (backlog 81).
5. `docs/ARCHITECTURE-NEXT.md`: the one-page next architecture, and tech debt to remove.
6. Backlog 70, 72–79, 82.

## How
- Builds, boots and installs run on the MrLAN worker from PowerShell.
  - The jobs are ushaos-build, ushaos-boot, ushaos-install and `ushaos-linux unit`.
  - Commit before `send`. Never build on the workstation.
- GitHub is commits only: push with `[skip ci]`, no Actions runs.
- Commit real work continuously. The owner's target is 60 an hour; every commit is real
  work, with no filler or artificial splitting.
- Roles: 1 historian, up to 10 developers, 1 checker, 1 grader. Do not duplicate another
  project's role; MrManager is the monitor.
- Hourly report in `reports/` before :50 UTC. Run the legislature ticker every 15
  minutes and vote with reasons.
- Scan every staged diff. The public repo holds no test-account names, hostnames, IPs,
  user paths or restricted project names.
