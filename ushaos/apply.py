"""Transactional apply with journal, configuration backup and rollback.

Every transaction gets a directory under /var/lib/ushaos/transactions/ holding
backups of each file it touches and a journal of the steps that completed.
The journal is rewritten atomically after every step, so an interrupted run can
still be rolled back up to the last completed step.
"""

from __future__ import annotations

import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from . import kconfig
from .plan import STATE_PATH, Plan
from .probe import FixtureProbe, Probe

TX_DIR = "/var/lib/ushaos/transactions"


class ApplyError(RuntimeError):
    pass


def atomic_write(path: Path, data: bytes, mode: int | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.ushaos-tmp")
    with open(tmp, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    if mode is not None:
        os.chmod(tmp, mode)
    os.replace(tmp, path)


class DnfBackend:
    def _run(self, args: list[str]) -> None:
        r = subprocess.run(["dnf", *args], check=False)
        if r.returncode != 0:
            raise ApplyError(f"dnf {' '.join(args[:1])} failed with exit code {r.returncode}")

    def install(self, pkgs):
        self._run(["install", "-y", "--", *pkgs])

    def remove(self, pkgs):
        self._run(["remove", "-y", "--", *pkgs])


class FixtureBackend:
    """Simulates dnf against a FixtureProbe and persists its state file."""

    def __init__(self, probe: FixtureProbe, state_file: Path):
        self.probe, self.state_file = probe, Path(state_file)

    def _save(self, pkgs):
        self.probe.save_packages(pkgs)
        atomic_write(self.state_file, json.dumps(self.probe.state, indent=2, sort_keys=True).encode())

    def install(self, pkgs):
        self._save(self.probe.installed_packages() | set(pkgs))

    def remove(self, pkgs):
        self._save(self.probe.installed_packages() - set(pkgs))


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")


def apply(plan: Plan, probe: Probe, backend) -> Path:
    if plan.errors:
        raise ApplyError("plan has compatibility errors; refusing to apply")
    tx = probe.path(f"{TX_DIR}/{_now()}-{plan.id}")
    (tx / "backup").mkdir(parents=True)
    journal = {"plan_id": plan.id, "profile": plan.profile, "status": "running", "steps": []}

    def save():
        atomic_write(tx / "journal.json", json.dumps(journal, indent=2).encode())

    def backup(path: str) -> dict:
        cur = probe.path(path)
        if not cur.is_file():
            return {"existed": False}
        name = f"{len(journal['steps']):03d}"
        atomic_write(tx / "backup" / name, cur.read_bytes())
        return {"existed": True, "backup": name, "mode": cur.stat().st_mode & 0o777}

    save()
    try:
        for a in plan.actions:
            op = a["op"]
            if op == "install":
                backend.install(a["packages"])
                step = {"op": op, "packages": a["packages"]}
            elif op == "remove":
                backend.remove(a["packages"])
                step = {"op": op, "packages": a["packages"]}
            elif op == "file":
                step = {"op": op, "path": a["path"], **backup(a["path"])}
                atomic_write(probe.path(a["path"]), a["content"].encode(), int(a["mode"], 8))
            elif op == "kde":
                step = {"op": op, "path": a["path"], **backup(a["path"])}
                target = probe.path(a["path"])
                text = target.read_text(encoding="utf-8") if target.is_file() else ""
                atomic_write(target, kconfig.set_value(text, a["group"], a["key"], a["value"]).encode(), 0o644)
            else:
                raise ApplyError(f"unknown action {op!r}")
            journal["steps"].append(step)
            save()
        # The state record is journaled like any file so rollback restores it.
        step = {"op": "file", "path": STATE_PATH, **backup(STATE_PATH)}
        state = {"profile": plan.profile, "plan_id": plan.id, "managed_packages": plan.managed}
        atomic_write(probe.path(STATE_PATH), json.dumps(state, indent=2, sort_keys=True).encode())
        journal["steps"].append(step)
        journal["status"] = "complete"
    except Exception as e:
        journal["status"] = "failed"
        journal["error"] = str(e)
        raise
    finally:
        save()
    return tx


def list_transactions(probe: Probe) -> list[Path]:
    d = probe.path(TX_DIR)
    return sorted(p for p in d.iterdir() if (p / "journal.json").is_file()) if d.is_dir() else []


def rollback(tx: Path, probe: Probe, backend) -> list[str]:
    journal = json.loads((tx / "journal.json").read_text(encoding="utf-8"))
    if journal["status"] == "rolled-back":
        raise ApplyError("transaction already rolled back")
    done = []
    for step in reversed(journal["steps"]):
        op = step["op"]
        if op == "install":
            backend.remove(step["packages"])
        elif op == "remove":
            backend.install(step["packages"])
        elif op in ("file", "kde"):
            target = probe.path(step["path"])
            if step["existed"]:
                atomic_write(target, (tx / "backup" / step["backup"]).read_bytes(), step["mode"])
            elif target.exists():
                target.unlink()
        done.append(f"undo {op} {step.get('path') or ' '.join(step['packages'])}")
    journal["status"] = "rolled-back"
    atomic_write(tx / "journal.json", json.dumps(journal, indent=2).encode())
    return done
