"""Boot health rollback (backlog 45, ADR 0014; after Fedora IoT's greenboot).

Each boot runs the administrator's checks: executables in required.d decide
whether the boot is healthy, those in wanted.d only warn. When the newest
applied transaction keeps failing boots, it is rolled back through the
ordinary journal. The transaction that was current at the first run (the
image's own) is the baseline and is never rolled back by this path.

`decide` is pure; the caller owns the state file and the rollback.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

STATE_PATH = "/var/lib/ushaos/boot-health.json"
REQUIRED = "/etc/ushaos/health/required.d"
WANTED = "/etc/ushaos/health/wanted.d"
DEFAULT_MAX_FAILURES = 3
CHECK_TIMEOUT_S = 300


def decide(state: dict, latest: str | None, healthy: bool,
           max_failures: int = DEFAULT_MAX_FAILURES) -> tuple[dict, str]:
    """Next state and the action: "baseline", "green", "red" (failing, but
    nothing new to blame), "counting" (a new transaction failed a boot) or
    "rollback" (it failed max_failures boots in a row)."""
    if "good" not in state:  # first run: whatever is applied now is the baseline
        return {"good": latest, "failures": 0}, "baseline"
    good = state["good"]
    if healthy:
        return {"good": latest, "failures": 0}, "green"
    if latest is None or latest == good:
        return {"good": good, "failures": 0}, "red"
    failures = state.get("failures", 0) + 1 if state.get("pending") == latest else 1
    if failures >= max_failures:
        return {"good": good, "failures": 0, "rolled_back": latest}, "rollback"
    return {"good": good, "pending": latest, "failures": failures}, "counting"


def checks(root: Path, directory: str) -> list[Path]:
    d = root / directory.lstrip("/")
    if not d.is_dir():
        return []
    return sorted(p for p in d.iterdir() if p.is_file() and os.access(p, os.X_OK))


def run_checks(root: Path, log=lambda line: None) -> bool:
    """True when every required check passes. Wanted checks only log."""
    healthy = True
    for directory, required in ((REQUIRED, True), (WANTED, False)):
        for check in checks(root, directory):
            try:
                rc = subprocess.run([str(check)], capture_output=True, timeout=CHECK_TIMEOUT_S).returncode
            except (OSError, subprocess.TimeoutExpired) as e:
                rc, detail = 1, f" ({type(e).__name__})"
            else:
                detail = ""
            verdict = "ok" if rc == 0 else ("FAIL" if required else "warn")
            log(f"{'required' if required else 'wanted'} {check.name} {verdict}{detail}")
            if rc != 0 and required:
                healthy = False
    return healthy
