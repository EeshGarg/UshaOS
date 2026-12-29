# Usha OS storage architecture (P1)

Status of everything here: **proposed** (ADR 0015). Levels used later:
implemented, automated test passed, VM verified, human verified. External
facts carry a source; other statements are design.

## 1. Storage Manager
One small app (`ushaos-storage`, a launcher like Devices and Drivers) over
`ushaos storage`. It reads and explains; specialist tools do the work.

| Need | Provided by | UshaOS part |
|---|---|---|
| Partitions, format, resize | [KDE Partition Manager](https://apps.kde.org/partitionmanager/) | open it |
| Usage visualization, directory sizes | [Filelight](https://apps.kde.org/filelight/) | open it at a mount (path argument to be verified) |
| Drive and volume inventory | [UDisks2 D-Bus](https://storaged.org/doc/udisks2-api/latest/) | thin list |
| Drive health | [smartctl](https://man.archlinux.org/man/smartctl.8.en) `-H`, `--json` | plain-language verdict |
| Btrfs usage, scrub, subvolumes | btrfs-progs | thin view |
| Snapshots | snapper ([JSON output](https://raw.githubusercontent.com/openSUSE/snapper/master/doc/snapper.xml.in)) | list, per ADR 0011; no root rollback |
| Content search | [Baloo](https://community.kde.org/Baloo) (does not index inside ZIP) | open Dolphin search |
| Backup health | restic ([JSON, exit codes](https://restic.readthedocs.io/en/stable/075_scripting.html)), borg or kopia | read last run; choose one tool in a later ADR |
| History, exhaustion forecast | none | own: daily local sample of used bytes; linear fit; "unknown" until enough samples |
| Compression, duplicates | compression provider (section 3) | show results |
| Cleanup (dnf cache, journal, unused Flatpak runtimes, trash, temp) | the owning tool | preview and explain |

**Views.** *Novice*: drives, free space, health in words, "what can I free?".
*Advanced*: filesystems, snapshots, backups, history, external and network
drives. *Expert*: UUIDs, SMART detail, subvolumes, the exact command behind
each action (ADR 0013).

**Cleanup rule.** Each item shows *what* (paths, size), *why* it is
considered unnecessary, and *restore*: yes (how), re-downloadable, or no.
Irreversible items are never preselected. Sizes are labelled as estimates;
shared Btrfs extents can make freed space smaller than file sizes.
Duplicates are reported, not deleted: copies on a backup volume are intended
redundancy.

Reads run unprivileged where possible. Privileged operations stay in upstream
tools with their own polkit prompts.

## 2. Dolphin service menu (prototype)
Plasma's format is described in the
[KDE service menu guide](https://develop.kde.org/docs/apps/dolphin/service-menus/):
files live in `kio/servicemenus` under the data directories and need
`Type=Service`, `MimeType` and `Actions`. Ship as
`image/overlay/usr/share/kio/servicemenus/ushaos-storage.desktop`, executable:

```ini
[Desktop Entry]
Type=Service
MimeType=application/octet-stream;
Actions=ushaosEstimate;ushaosCompress;ushaosVerify;
X-KDE-Submenu=Usha storage
X-KDE-Protocols=file
X-KDE-MaxNumberOfUrls=1

[Desktop Action ushaosEstimate]
Name=Estimate compression
Icon=view-statistics
Exec=ushaos-storage estimate %f

[Desktop Action ushaosCompress]
Name=Compress (keeps the original)
Icon=archive-insert
Exec=ushaos-storage compress %f

[Desktop Action ushaosVerify]
Name=Verify compressed copy
Icon=dialog-ok
Exec=ushaos-storage verify %f
```

There is no Restore action until a provider offers restore. The MIME type is
the guide's "all files" value; folders are out of the prototype.

`/usr/bin/ushaos-storage` is a short shell script: it runs
`ushaos storage <op> -- "$file"` and shows progress and the result with
`kdialog`, passing the path as one argument, never through `eval`.
`ushaos storage` is Python stdlib and does not run the planner's probe.

**No provider installed:** the menu still appears, and every action says:
"No compression provider is installed. UshaOS cannot estimate, compress or
verify files yet. Nothing was changed." Exit code 3. No download is offered.

Tests to add: the menu's `Exec` target exists; `tools/image.py` sets the
executable bits; a fake provider and the no-provider case.

## 3. Provider interface: requested, not yet available
This is what `ushaos storage` needs from a provider, here the compression
engine. It assumes nothing about how the engine works.

**Registration.** A provider package installs one JSON file in
`/usr/share/ushaos/storage-providers/`:
`{"schema": 1, "id": "...", "command": ["..."], "operations": ["estimate","compress","verify"]}`.
UshaOS runs `command` as an argument array, without a shell, writes one
request object to stdin and reads JSON lines from stdout. stderr is for logs.

**Request**
```json
{"schema": 1, "request_id": "uuid", "operation": "estimate|compress|verify",
 "input": "/path/chosen/by/user", "output": "/path/new/file-or-null",
 "lossless": true, "dry_run": false}
```
**Events** (one object per line; exactly one `result` or `error` ends it)
```json
{"schema": 1, "request_id": "uuid", "event": "progress",
 "done_bytes": 0, "total_bytes": 0}
{"schema": 1, "request_id": "uuid", "event": "result", "status": "ok|no_gain|unsupported",
 "input_bytes": 0, "output_bytes": 0, "estimated": true, "lossless": true,
 "input_sha256": "...", "output_sha256": "...", "verified": false}
{"schema": 1, "request_id": "uuid", "event": "error", "code": "string",
 "message": "for a person", "changed_files": false}
```
**Exit codes:** 0 result delivered; 1 operation failed; 2 bad request or
unsupported schema; 3 unavailable (missing dependency); 130 cancelled.
Unknown codes and a missing final event are failures.

**Guarantees requested**
- Single file per request; estimate and `dry_run` write nothing.
- The original is never modified, replaced or deleted. Output is a new file
  and an existing path is never overwritten.
- Compress reports success only after verifying the output; UshaOS also
  requires `verified: true` before presenting it as usable.
- SIGTERM leaves no partial file under the final name.
- Works offline, no telemetry. Additive fields keep the schema number.
- Later, advertised through `operations`: restore, duplicates, batches.

UshaOS records each job (input, output, hashes) locally, so Verify can be run
later on the compressed copy.

## 4. Filesystem compression and benchmarks
Fedora enabled transparent Btrfs compression (`compress=zstd:1`) for new
Btrfs installs in
[Fedora 34](https://fedoraproject.org/wiki/Changes/BtrfsTransparentCompression).
UshaOS installs from a live image, so whether an installed UshaOS has the
option must be checked in the installed-disk test.

**Already-compressed data.** With `compress`, Btrfs gives up on data that
does not shrink, using heuristics and a per-file flag; `compress-force` is
discouraged
([Btrfs compression](https://btrfs.readthedocs.io/en/latest/Compression.html)).
So: never use `compress-force`; do not defragment to recompress, because
[defragmenting can break shared extents](https://btrfs.readthedocs.io/en/latest/btrfs-filesystem.html)
and grow usage; report JPEG, video and archives as "little filesystem gain".
Format-aware gains are the provider's job.

**Edition policy (proposed, pending data)**

| Editions | Policy to test |
|---|---|
| Desktop, Server, Network, Absolute | keep Fedora's `zstd:1` |
| Minima | `zstd:1`; compare install size and idle CPU |
| Embedded | flash wear first: compare `zstd:1` with higher levels for read-mostly system data; limit write-heavy sampling and indexing |

**Plan.** Disposable VMs only. Variants: `none`, `zstd:1`, `zstd:3`; same
image, VM shape and host disk; at least 5 runs, median and spread.

| Metric | Method |
|---|---|
| Install size | used bytes after install and first boot |
| Install time, boot time | install-test phase report; `systemd-analyze` |
| Sequential and random I/O | fio with [JSON output](https://fio.readthedocs.io/en/latest/fio_doc.html), using both compressible and random data |
| CPU | CPU seconds during install and fio |
| Write amplification | device bytes written / file bytes written, from sectors written in `/sys/block/<dev>/stat` ([512-byte units](https://docs.kernel.org/block/stat.html)) |

VM write counts do not measure flash-internal wear; that needs real hardware.
MrLAN has UshaOS jobs for tests, builds, boot and vm-smoke, but no storage
benchmark. It needs a new job, requested from MrManager, after P0.

## 5. Portable paths
A collection is a folder with an identity file at its root,
`.ushaos-collection.json`:

```json
{"schema": 1, "collection_id": "uuid4", "name": "Family photos",
 "created": "2026-12-29T00:00:00Z"}
```
- The local registry (under `$XDG_STATE_HOME/ushaos/`) maps `collection_id`
  to `{volume_uuid, path_on_volume}`.
- Indexes and job records store `(collection_id, relative path, size,
  sha256)`. Paths use `/`, never begin with `/` and never contain `..`.
- Mount points are looked up at run time from UDisks2 by filesystem UUID.

**Remap flow.** Resolve the recorded UUID and path, then check the identity
file. If that fails, look for the ID at the top level of mounted volumes;
otherwise ask the user to pick the folder. Check a sample of hashes, then
update only the registry. Two live copies with one ID are a conflict the user
resolves (keep as backup, or give one a new ID). Nothing is moved.

## 6. KDE Connect for Continuity
**Already does:** file and link sharing, phone file browsing, notifications,
media control, SMS and run-commands, with Android and iOS apps and desktop
builds including Windows and macOS; uses ports 1714-1764 TCP/UDP
([KDE UserBase](https://userbase.kde.org/KDEConnect)).

**Gaps:** iOS lacks notification sync, SMS and background connection; some
features work in one direction only (same source). It is not designed here as
backup, resumable bulk sync, or a compute channel.

**Security:** traffic uses TLS
([README](https://raw.githubusercontent.com/KDE/kdeconnect-kde/master/README.md)).
Pairing must be accepted on the other device; the verification key is derived
from both public keys and a timestamp, and clocks more than 30 minutes apart
are rejected
([pairinghandler.cpp](https://raw.githubusercontent.com/KDE/kdeconnect-kde/master/core/backends/pairinghandler.cpp)).

**Recommendation:** use it unchanged for phone pairing and user-initiated
single transfers. First-run help: compare the key on both screens; keep
run-commands empty. Verify in VMs that each edition's firewall allows it only
where wanted. Status: not verified.

## 7. Hardware capability discovery
Reuse `ushaos/hardware.py` `capabilities()`: CPU level, virtualization, GPU,
NPU, battery, portable chassis, VM guest. Use it to choose defaults (for
example, no background analysis on battery) and to describe a machine to
MrManager. It does not report RAM, core count, free space or drive type
(SSD or rotating); read those in `ushaos storage`, or add them as pure
functions with fixtures. Presence of a GPU or NPU is not proof a provider
can use it.

## 8. Distributed compute: MrManager and MrLAN boundary
| Party | Does |
|---|---|
| UshaOS | shows the choice, gets consent, prepares the job, verifies results |
| MrManager | decides whether, where and when |
| MrLAN | authenticates machines, transfers, runs, recovers |
| Provider | does the compression |

- Default is local. No file is uploaded in the background.
- "Process using distributed compute" lists the files, total size and target
  machines, and needs confirmation for that job. No standing "send anything".
- A job manifest holds collection ID, relative paths, sizes and hashes; only
  listed files are sent.
- Results return as new files, checked by hash and provider verify.
  Originals stay. A lost worker means re-queue or run locally.
- Workers delete their copies; the report says if that is unconfirmed.
- UshaOS opens no transfer channel of its own. If either service is absent,
  the action says so. Interfaces are to be agreed; none is assumed.

## 9. Acceptance demos (the directive's 12)
| Order | Demo | Needs |
|---|---|---|
| First | 8 move and reconnect a collection | section 5; two virtual disks |
| First | 11 install and use without a terminal | menu and app; only for features that exist |
| First | 12 basic workflow offline | same, in a VM with no network |
| Next | 1 right-click estimate | menu plus a real provider |
| Next | 2 compress and verify restoration | provider; restore is not offered yet |
| Next | 10 restore from snapshot | ADR 0011 `restore-points`, a `/home` snapshot config, installed VM |
| Next | 9 duplicates, keeping backups | provider or a size-then-hash scan; backup volume marking |
| Later | 5 transfer between machines | two VMs, KDE Connect or MrLAN |
| Later | 3 browse archive | verify what Ark already does; otherwise provider |
| Later | 4 search synthetic Gmail archive | synthetic mbox; an owner for mail indexing |
| Later | 6, 7 distributed work and worker loss | provider, MrManager and MrLAN interfaces |

Until a real provider exists, demos using a fake one test UshaOS only and
must not be shown as compression working.
