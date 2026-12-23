# UshaOS

Deterministic transformation of a traditional (mutable) Fedora KDE install into
an UshaOS system, on top of Fedora's own repositories, dnf and RPM.

```
ushaos profiles                       # list Chameleon profiles
ushaos hardware                       # discovered capabilities
ushaos plan [--profile desktop]       # dry run, read-only (--json for machines)
ushaos apply --yes                    # change the system (root, Fedora KDE only)
ushaos history                        # transactions
ushaos rollback [TRANSACTION] --yes   # undo, latest by default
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

## Development

Never run `apply` on a development machine. Use fixtures or a disposable VM:

```
python -m unittest discover -s tests -t .
python -m ushaos --fixture COPY/state.json --root COPY/root plan
```

Copy `tests/fixtures/fedora-kde-41` first; fixture `apply` writes to it.

Full end-to-end validation: `tools/vm-smoke.sh` inside a snapshotted, disposable
Fedora KDE VM (it refuses to run on bare metal).
