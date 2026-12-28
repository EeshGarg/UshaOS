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
  being changed. RAM at most 70% while workers have room; full suites run in
  CI. Never builds images, never runs apply/rollback live.
- ISO builds: free GitHub-hosted runners, in a disposable privileged
  container. Cost: none (public repository).
- MrLAN fleet workers (within their operating windows): the dispatcher runs npm jobs on
  Windows workers only, so no UshaOS job is eligible today. Re-check when
  Linux/container jobs are supported. Never claim distribution from
  connectivity alone.

## Storage
- Images, VM disks and build output never enter git (`.gitignore`).
- CI keeps evidence (checksums, package lists, logs, screenshots) for 14
  days. ISOs are not uploaded until the release gate (ADR 0005).
- Repository today: about 1 MB including history.

## Release gate (ISO)
Remix branding verified; boot test PASS under UEFI and Secure Boot; checksums
and package manifest; known limitations documented (`docs/iso.md`); owner
approval. Only then publish.
