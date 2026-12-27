# UshaOS worker agent: design draft (distributed computing, owner directive 2026-12-27)

Status: design only. No worker is reachable until the owner is back onsite.
The split, agreed with MrManager: MrManager owns scheduling, the registry
and the protocol. UshaOS owns the worker-side agent, edition integration
and reproducible environment deployment.

## What a UshaOS worker is
A machine running the `server` edition (or any edition with the `vm`
feature) that has opted in. Opting in is a journaled `ushaos apply
--enable worker`, so `ushaos rollback` or `revert` removes it like any
other change. The feature does not exist yet. It is the first thing to
build after the protocol spec.

## What it reuses (take proven FOSS, ADR 0007)
- **Podman** runs jobs: rootless containers with no daemon. Each job is
  one container with explicit CPU, memory and pids limits.
- **libvirt / USHA VM** runs jobs that need a whole OS, such as ISO boot
  tests.
- **systemd** runs the agent as a hardened unit (DynamicUser,
  ProtectSystem=strict, a socket for the local API), and shapes resources
  through slices.
- **cloud-init / kickstart** deploy reproducible workers. A kickstart that
  installs the server edition and applies `--enable worker` is a whole
  worker. Nix is not needed while the base is Fedora: pinned image digests
  plus `image/upstream.lock.json` already give reproducibility.
- **WireGuard** (in the network edition) links workers to the coordinator,
  instead of an always-open port.

## Agent responsibilities
1. **Register** with MrManager's registry. It reports capabilities taken
   from `ushaos hardware` (CPU, RAM, KVM, arch) and the edition. It never
   reports what it cannot measure; unknown stays unknown.
2. **Leases come from the coordinator** (protocol v1 is push: MrManager's
   spec, org-research section 4). The agent still refuses a start that
   would break its budget: free RAM above max(2 GiB, 10%) and load under
   its ceiling.
3. **Run one job at a time per slice.** Each job:
   - starts from a pinned image digest;
   - mounts only its declared inputs;
   - produces outputs plus an evidence record: exit code, durations, the
     hashes of its outputs, and the `rapidfire.testcache/1` record for test
     jobs.
4. **Report** results, then remove everything the job created.
5. **Refuse** jobs with no declared inputs, no limits, a privileged mode
   that its class does not allow, or images outside the allowlist.

## Job classes (first set)
| Class | Runs as | Example |
|---|---|---|
| test | rootless Podman | `python tools/testcache.py run` on a checkout |
| build | privileged container, disposable | `tools/build-iso.sh` for one edition |
| boot | libvirt/QEMU guest | `tools/boot-test.sh` on a built ISO |

## Security boundaries
- No credentials on workers beyond their own registration key. Signing
  keys never leave their owners (the .LEXE rule applies here too).
- No job reaches the owner's network except through the WireGuard link.
- Every privileged class is opt-in per worker and is journaled.

## Review notes sent to MrManager (2026-12-27)
- `admin` on Linux is true for euid 0, a working `sudo -n`, or membership
  in wheel, docker or libvirt, with the reasons listed.
- Privileged builds run only inside a disposable per-job VM, never on the
  host. This needs a `sandbox` capability and a `privileged-in-sandbox`
  job class.
- Archive extraction uses `python3 -I` tarfile `filter='data'`. The spec
  also needs rules for hardlinks and for setuid/ownership stripping.
- `gpu.vram_mb` and `gpu.driver` may be unknown (null).
- The SSH key uses a `command=` forced command for the agent verbs.

## Open questions for the protocol review
- Lease renewal interval and how to recover a crashed job.
- Where outputs are stored: shared storage or a pull by the coordinator.
- Whether `boot` jobs need nested virtualization, or whether only
  bare-metal workers take them.
