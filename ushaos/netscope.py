"""Per-app network allow lists (ADR 0009 step 2, experimental).

Measured on Fedora 45: IPAddressDeny= on a user scope does not block traffic,
but a scope started by root for the same user does. This helper is the root
half: it starts the program as the calling user in a transient system scope
whose IP access list comes from /etc/ushaos/net/<app>.policy. Everything not
allowed is denied. Nothing persists after the program exits.

Run it through pkexec (`ushaos-net`), which sets PKEXEC_UID. Parsing and the
command line it builds are pure, so they are tested without root.
"""

from __future__ import annotations

import ipaddress
import os
import re
import sys
from pathlib import Path

POLICY_DIR = Path("/etc/ushaos/net")
CONFINE = "/usr/libexec/ushaos/net-confine"  # hides the user's service manager (escape fix)
APP_NAME = re.compile(r"[a-z0-9][a-z0-9._-]{0,63}\Z")
KEYWORDS = ("localhost", "link-local", "multicast")
# Only what a desktop program needs to reach its display, session bus and locale.
PASS_ENV = ("DISPLAY", "WAYLAND_DISPLAY", "XAUTHORITY", "XDG_RUNTIME_DIR",
            "DBUS_SESSION_BUS_ADDRESS", "LANG", "LC_ALL", "XDG_CURRENT_DESKTOP")


class PolicyError(ValueError):
    pass


def parse_policy(text: str) -> tuple[str, ...]:
    """Return the allowed entries: keywords or normalized networks, in order."""
    allowed: list[str] = []
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) != 2 or parts[0] != "allow":
            raise PolicyError(f"line {n}: expected 'allow <network|{'|'.join(KEYWORDS)}>'")
        value = parts[1]
        if value not in KEYWORDS:
            try:
                value = str(ipaddress.ip_network(value, strict=False))
            except ValueError:
                raise PolicyError(f"line {n}: not a network: {parts[1]}") from None
        if value not in allowed:
            allowed.append(value)
    return tuple(allowed)


def load_policy(app: str, policy_dir: Path = POLICY_DIR) -> tuple[str, ...]:
    if not APP_NAME.match(app):
        raise PolicyError(f"invalid app name: {app!r}")
    path = policy_dir / f"{app}.policy"
    try:
        return parse_policy(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise PolicyError(f"no policy for {app}: {path}") from None


def build_argv(uid: int, app: str, allowed: tuple[str, ...], env: dict[str, str],
               command: list[str], account: tuple[str, ...] = ()) -> list[str]:
    """The systemd-run command that starts `command` as `uid` under the policy.
    `account` is the target user's HOME, USER and PATH, set by root, never by the caller."""
    if uid <= 0:
        raise PolicyError("refusing to run a program as root")
    if not command:
        raise PolicyError("no program given")
    argv = ["systemd-run", "--scope", "--quiet", f"--uid={uid}",
            f"--unit=ushaos-net-{app}-{os.getpid()}",
            "-p", "IPAddressDeny=any"]
    if allowed:
        argv += ["-p", "IPAddressAllow=" + " ".join(allowed)]
    passed = [f"{k}={env[k]}" for k in PASS_ENV if k in env and "\n" not in env[k]]
    return argv + ["--", "/usr/bin/env", "-i", *account, *passed, CONFINE, *command]


def _uid() -> int:
    """The calling user: PKEXEC_UID under pkexec, or --uid only when run by root itself."""
    if os.geteuid() != 0:
        raise PolicyError("needs root: run it through ushaos-net (pkexec)")
    value = os.environ.get("PKEXEC_UID")
    if value is None:
        raise PolicyError("not started by pkexec; root callers must pass --uid")
    return int(value)


def parse_args(argv: list[str], root_caller: bool) -> tuple[int | None, dict[str, str], str, list[str]]:
    """[--uid N] [--env K=V]... <app> -- <program> [args...]. pkexec clears the
    environment, so the user half passes the display variables as arguments."""
    uid, env = None, {}
    while argv[:1] in (["--uid"], ["--env"]) and len(argv) > 1:
        if argv[0] == "--uid":
            if not root_caller:
                raise PolicyError("--uid is only for root's own tests")
            uid = int(argv[1])
        elif "=" in argv[1]:
            k, v = argv[1].split("=", 1)
            if k in PASS_ENV:
                env[k] = v
        argv = argv[2:]
    if len(argv) < 3 or argv[1] != "--":
        raise PolicyError("usage: ushaos-net <app> -- <program> [args...]")
    return uid, env, argv[0], argv[2:]


def main(argv: list[str]) -> int:
    try:
        root_caller = os.getuid() == 0 and "PKEXEC_UID" not in os.environ
        uid, env, app, command = parse_args(argv, root_caller)
        uid = uid if uid is not None else _uid()
        import pwd  # POSIX only; the pure functions above stay testable everywhere
        pw = pwd.getpwuid(uid)
        account = (f"HOME={pw.pw_dir}", f"USER={pw.pw_name}", f"LOGNAME={pw.pw_name}",
                   "PATH=/usr/local/bin:/usr/bin")
        argv_run = build_argv(uid, app, load_policy(app), env, command, account)
    except (PolicyError, ValueError, KeyError) as e:
        print(f"ushaos-net: {e}", file=sys.stderr)
        return 2
    os.execvp(argv_run[0], argv_run)
    return 127  # not reached


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
