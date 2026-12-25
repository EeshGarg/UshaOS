"""`ushaos run`: start a program with a CPU priority and resource limits.

Windows' Task Manager sets a process's priority and affinity, and macOS has
App Nap; on Linux the means exist (cgroups v2 through systemd) but take a
`systemd-run` command line few users know. This builds that command line.
Unlike network policy (ADR 0009), CPU, memory and I/O limits are enforced by
the kernel in the user's own scope: no root, no polkit.
"""

from __future__ import annotations

import re

# CPUWeight/IOWeight range 1..10000, default 100. "high" only competes with the
# user's other programs: a user scope cannot take CPU from other users or
# from the system, and a negative nice value would need root.
PRIORITY = {"background": (1, 19, 1), "low": (20, 10, 20), "normal": (100, 0, 100), "high": (500, 0, 500)}
_SIZE = re.compile(r"[1-9][0-9]*[KMGT]?|[1-9][0-9]?%|100%")
_CPUSET = re.compile(r"[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*")


class RunError(ValueError):
    pass


def properties(priority: str = "normal", memory: str | None = None, cpus: str | None = None,
               cpu_set: str | None = None) -> list[str]:
    """systemd unit properties for the requested limits, validated."""
    if priority not in PRIORITY:
        raise RunError(f"priority must be one of {', '.join(PRIORITY)}")
    cpu_w, _nice, io_w = PRIORITY[priority]
    props = [f"CPUWeight={cpu_w}", f"IOWeight={io_w}"]
    if memory is not None:
        if not _SIZE.fullmatch(memory):
            raise RunError("memory is a size such as 512M, 4G or 50%")
        props.append(f"MemoryMax={memory}")
    if cpus is not None:
        try:
            n = float(cpus)
        except ValueError:
            n = 0
        if not 0 < n <= 4096:
            raise RunError("cpus is a number of CPUs such as 2 or 0.5")
        props.append(f"CPUQuota={round(n * 100)}%")
    if cpu_set is not None and not _CPUSET.fullmatch(cpu_set):
        raise RunError("cpu-set is a CPU list such as 0-3 or 0,2")
    return props


def build_argv(command: list[str], **limits) -> list[str]:
    if not command:
        raise RunError("no command given: ushaos run [limits] -- COMMAND")
    argv = ["systemd-run", "--user", "--scope", "--quiet", "--collect"]
    nice = PRIORITY.get(limits.get("priority", "normal"), (0, 0, 0))[1]
    if nice:  # a scope takes no exec properties; systemd-run renices what it starts
        argv.append(f"--nice={nice}")
    for p in properties(**limits):
        argv += ["-p", p]
    argv.append("--")
    # AllowedCPUs needs the cpuset controller, which systemd does not delegate
    # to user managers (measured: cpu io memory pids only, ISO 51724047178), so
    # the property would be accepted and ignored. CPU affinity needs no cgroup.
    if limits.get("cpu_set") is not None:
        argv += ["taskset", "--cpu-list", limits["cpu_set"]]
    return argv + list(command)
