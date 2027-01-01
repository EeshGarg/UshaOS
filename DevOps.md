# UshaOS DevOps

## Tracks and branches
- A, stable: `rapid-fire/foundation`. B, harmonization:
  `rapid-fire/harmonization/<scope>`. C, experimental:
  `rapid-fire/experimental/<scope>` (the ISO pipeline lives on
  `rapid-fire/experimental/iso` until a boot test passes).
- Nothing merges to `main` without owner approval. Commit logical units
  promptly: no empty commits, no artificial fragmentation.

## Verification
| Gate | Where | Command |
|------|-------|---------|
| Unit, property, CLI | CI: Ubuntu/Windows, Python 3.11/3.13 | `python -m unittest discover -s tests -t .` |
| Fedora container | CI (`fedora` job) | same, plus a read-only live plan |
| Live apply/rollback | CI (`live-fedora-kde`) | `tools/vm-smoke.sh` in a disposable container |
| Soak | CI daily (`soak`), local on demand | `USHAOS_PROP_SCALE=20 python -m unittest tests.test_properties` |
| ISO build and boot | CI (`iso`) | `tools/build-iso.sh`, `tools/boot-test.sh` (UEFI, Secure Boot) |
| Install and update | CI (`iso`) | `tools/install-test.sh` under Secure Boot |
| Reproducibility | CI artifacts | `tools/image.py rootfs-diff` on two builds' manifests |

Untested work is never reported as verified. A VM boot is not
physical-hardware verification.

### Scarce compute (owner directive 2026-12-27, bill 2026-12-27T07:00Z/major#1)
GitHub is for commits only (`[skip ci]`); Bessie and Precision run full
suites and ISO builds when they are reachable again. Locally, run tests
through the result cache:

    python tools/testcache.py run [tests.test_x ...]   # skips unchanged passes
    python tools/testcache.py status

A module runs again only when its input hash changes (test file,
the repo modules it imports, `manifests/`, `image/`, `tools/`,
`tests/fixtures/`, interpreter version). Bytecode stays on disk. A module
does not start below 1.5 GiB free RAM. Lanes deferred with `--defer
MODULE=REASON` are reported as deferred, never as passed. Always run the
changed code's tests and the guards (`test_knowledge_policy`, `test_hygiene`,
`test_verify`). Full suite and soak run on a MrLAN worker from PowerShell:
`offload-test.ps1 -Repo <repo> -Worker <worker>` runs `npm test` (the
package.json shim runs the unit suite), and `-Job check` runs the soak
(`tests.test_properties` at `USHAOS_PROP_SCALE=20`). A cached pass is local evidence only: release still needs a
full suite on a worker, and unverified pushes are marked "unverified,
awaiting worker".

## Compute placement
- Development workstation (coordinator): coordination and single test files
  being changed. RAM at most 70% (hard ceiling 90%). Never builds images,
  never runs apply/rollback live.
- ISO builds, boot tests and the timed install: the MrLAN worker (Precision),
  in a disposable container, from PowerShell (`fleet.mjs start precision
  <snapshot> ushaos-build|ushaos-boot|ushaos-install ...`). GitHub Actions is
  off for billing (owner, 2026-12-27): commits only, with `[skip ci]`.
- Full suite and soak: the MrLAN worker as above (`offload-test.ps1`).

## Storage
- Images, VM disks and build output never enter git (`.gitignore`).
- CI keeps evidence (checksums, package lists, logs, screenshots) for 14
  days. ISOs are not uploaded until the release gate (ADR 0005).
- Repository today: about 1 MB including history.

## Release gate (ISO)
Remix branding verified; boot test PASS under UEFI and Secure Boot; checksums
and package manifest; known limitations documented (`docs/iso.md`); owner
approval. Only then publish.

## DevOps Doctrine v3 compliance (backlog 71, 2027-01-01)
Measured against the public edition, `docs/DevOps-Doctrine-v3.md`. "Met"
means something in this repository does it today. Each gap has a backlog row.

| Requirement (section) | State | Evidence or gap | Backlog |
|---|---|---|---|
| Five stages with gates (2) | partial | Backlog rows carry a done-when test and a state; no stage field per item | 73 |
| Rollback path for every deployment (2) | met | Journal, `ushaos revert`, rescue entry (ADR 0017) | - |
| Required live folders (7) | partial | Present: competitors, tools, reports, tests, docs, questions. Missing: ai-ops (AI_OPS.md at the top), research, history (under docs/history), scripts (under tools), demos (outside the repo, by size), roadmap (docs/roadmap.md), crossbreeding, release | 74 |
| Push at ten commits ahead (8) | met | Every commit is pushed (`[skip ci]`) | - |
| Move on while compute runs (8) | met | Builds run on the worker while the next item is worked | - |
| Offload mechanical work (8) | met | Builds, boots, installs, full suite on MrLAN | - |
| Competitor list with missing features (8) | partial | `competitors/` lists competitors; the founder asks for their features to be implemented: no table of feature, owner and state | 75 |
| Heartbeat and hourly report (8) | met | MrManager registration, `reports/` hourly, legislature ticker | - |
| Orders from an uploaded PDF, with receipts (8) | partial | Postmortems are recorded (docs/history); no acknowledgment and completion receipt per order item | 76 |
| Backup verification (8) | partial | Demo images are hashed and checked on copy; no restore test | 77 |
| Budget per item (8) | gap | No unit or maximum on backlog items | 73 |
| Independent verification (8) | partial | Tests are machine checks; no separate verifier agent reviews changes | 78 |
| Shared test cache (8) | met | `tools/testcache.py` | - |
| Persistent historians (8) | partial | `docs/history/` kept by hand at milestones; no historian role | 74 |
| Critical measurements (8) | partial | Install and boot times measured (docs/INSTALL_PERFORMANCE.md); cost per feature, regression rate, time blocked not tracked | 79 |
