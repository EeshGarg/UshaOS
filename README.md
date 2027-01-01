# UshaOS

Deterministic transformation of a traditional (mutable) Fedora KDE install into
an UshaOS system, on top of Fedora's own repositories, dnf and RPM.

```
ushaos profiles                       # list Chameleon profiles
ushaos hardware                       # discovered capabilities
ushaos devices                        # PCI and Hyper-V devices, their drivers, and any without one
ushaos features                       # opt-in features: NAME on|off (UshaOS Setup uses this)
ushaos plan [--profile desktop]       # dry run, read-only (--json for machines)
ushaos apply --yes                    # change the system (root, Fedora KDE only)
ushaos apply --enable brave --yes     # opt in: Brave Origin from Brave's repository
ushaos apply --enable onlyoffice --yes  # opt in: ONLYOFFICE, HandBrake (handbrake), VSCodium (vscodium) from Flathub
ushaos apply --enable vm --yes        # opt in: USHA VM (KVM/libvirt, virt-manager)
ushaos history [TRANSACTION]          # transactions, or what one changed
ushaos apply --enable vpn --yes       # opt in: Proton VPN CLI from Proton's repository, for Rapid Auto VPN
ushaos rollback [TRANSACTION] --yes   # undo, latest by default
ushaos revert --yes                   # undo everything: back to plain Fedora
ushaos apply --confirm 10 --yes       # undone automatically unless `ushaos confirm` runs within 10 min
ushaos boot-health                    # boot checks; rolls back a transaction that keeps failing boots (ADR 0014)
ushaos switch base --yes              # change profile (revert, then apply), keeping enabled features
ushaos mcp                            # read-only MCP server on stdio (plan, hardware, history)
```

Run with `python3 -m ushaos` from a checkout; needs only Python 3.11+
(`sudo dnf install python3` if it is missing; minimal Fedora images lack it).

## How it works

1. **Manifests** (`manifests/profiles/*.toml`) declare packages, files, KDE
   system defaults and hardware-conditional packages. Profiles `extend` others
   (Chameleon layering); only `base` and `desktop` exist today.
2. **Probe** reads OS release, installed RPMs and hardware (read-only).
3. **Plan** computes an ordered, deterministic action list with a stable id.
   An empty plan means the system already matches (idempotent).
4. **Apply** journals each step under `/var/lib/ushaos/transactions/`, backing
   up every file before changing it. **Rollback** replays the journal in reverse.
5. **Upgrades**: packages a previous run installed but the profile no longer
   wants are reported as released and left installed, never removed silently.

Refused targets: non-Fedora, non-KDE variants, versions below the profile
minimum, and image-based (ostree) systems.
UshaOS manages regular files only, and refuses symlinked targets.

**Crash recovery:** if apply or rollback is interrupted, run
`ushaos rollback --yes` again. Rollback resumes from the journal, and every
undo step is safe to repeat. If dnf refuses to remove a dependency that is
still needed, rollback reports it as "kept by dnf" rather than dropping it
silently.

**Exit codes:**

| Code | Meaning |
|------|---------|
| 0 | Success, or nothing to do |
| 1 | Refused (not root, no `--yes`) or the transaction was not found |
| 2 | Manifest error, or invalid command line |
| 3 | Incompatible system or feature (the plan lists why) |
| 4 | Apply or rollback failed, or another transaction is running |

## Development

Never run `apply` on a development machine. Use fixtures or a disposable VM:

```
python -m unittest discover -s tests -t .
USHAOS_PROP_SCALE=20 python -m unittest tests.test_properties   # long soak
python -m ushaos --fixture COPY/state.json --root COPY/root plan
```

Copy `tests/fixtures/fedora-kde-41` first; fixture `apply` writes to it.

Full end-to-end validation: `tools/vm-smoke.sh` inside a snapshotted, disposable
Fedora KDE VM (it refuses to run on bare metal).
