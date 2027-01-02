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
  - Its session handed over on 2027-01-01. Read `docs/HANDOFF.md` on its branch
    `integration/combined` (5e82c58 at 00:40Z).
  - Windows passed 813/813. Fedora and Ubuntu are rerunning on 5e82c58.
  - `rapid-fire/experimental/deflate-edge-cases` is a probe and not for merging: three of
    its four cases fail until the owner decides a format question (in its handoff).
  - That branch has rewritten history (AI attribution removed, files identical). GitHub's
    `main`, its other branches and its release tag still have the old history.
  - Fast-forwarding main to it therefore needs a force-push, which is waiting on the owner.
  - Fetch first; never merge from an old clone.
  - Its Precision jobs, with results pending at handoff:
    - `lexe-linux` 29b7666769ac-f4ba2ae20f19
    - `ctest` 29b7666769ac-a735c5d3439f
    - `lexe-ubuntu` 29b7666769ac-31f04f77e063
  - Still open: fuzz_stream has not been compiled since it was carried over; the
    installer/console redesign branch and six format rules (listed in its handoff).
  - Local only, never commit: `AI_OPS.md`, `reports/`, `competitors/`, `.mrm/`.
  - The old-history backup is in the private `.lexe data` folder.
  - Pinned at 085b2c9 on `integration/combined` (3f7d664, plus e7c65ff for the samples
    folder).
    - Verified in a built image's UEFI boot: runtime, integration, sample install, doctor
      and run all ok (build e7c65ff5b0f5-e1170656a341.bfaa8530).
    - Move the pin to main once GitHub's main is replaced. Never use or ship .LEXE signing
      keys (CLAUDE.md).
- `patentpurge/`: Patent Purge folds in once PP finishes its own work. Run
  `sh tools/sync-repos.sh patentpurge` then.
  - The repository is private: nothing of it goes into UshaOS's public history.

## Open work, in order
1. Publish the UshaOS history without the AI co-author trailer (owner directive 2027-01-01).
   - Built and verified on 2027-01-01 against a mirror backup: 418 commits, 397 trailers
     removed. All trees, authors and dates are identical.
   - A bundle backup is kept outside the repository (`demos/UshaOS/.history-backup/`).
   - The force-push was blocked by the permission check and waits for the owner to allow
     it. Redo it from a fresh mirror with `git filter-repo --message-callback`, and push with
     `--force-with-lease` per ref.
   - Then publish the old-to-new commit map and reset local branches to origin.
   - The `commit-msg` hook blocks new trailers. RapidAutoVPN still has 6 trailers in its
     history.
2. .LEXE: the jobs above, then the main update (above).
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
