"""Read-only MCP server over stdio (newline-delimited JSON-RPC 2.0).

`ushaos mcp` lets AI tools and scripts query a system's UshaOS state: the
plan for a profile, discovered hardware, transaction history and the
available profiles. Nothing here changes the system: apply, rollback and
revert stay behind the confirmed CLI commands and their journal.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Callable, TextIO

from . import __version__
from . import apply as tx
from . import plan as planner
from .hardware import capabilities
from .manifest import ManifestError, list_profiles, load_profile

PROTOCOL = "2025-06-18"

TOOLS = [
    {"name": "plan", "description": "Dry-run plan for a Chameleon profile: what UshaOS would change.",
     "inputSchema": {"type": "object", "properties": {
         "profile": {"type": "string", "default": "desktop"},
         "enable": {"type": "array", "items": {"type": "string"}, "default": []}},
         "additionalProperties": False}},
    {"name": "hardware", "description": "Capabilities discovered on this machine.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}},
    {"name": "history", "description": "UshaOS transactions with their status.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}},
    {"name": "profiles", "description": "Available Chameleon profiles.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}},
]


class ToolError(Exception):
    pass


def _call(name: str, args: dict, probe, manifests: Path):
    if name == "plan":
        enable = args.get("enable", [])
        if not isinstance(enable, list) or not all(isinstance(e, str) for e in enable):
            raise ToolError("enable must be a list of feature names")
        try:
            profile = load_profile(manifests, str(args.get("profile", "desktop")))
        except ManifestError as e:
            raise ToolError(f"manifest error: {e}") from None
        return planner.build(profile, probe, set(enable)).to_dict()
    if name == "hardware":
        return {"capabilities": capabilities(probe.hardware_raw())}
    if name == "history":
        out = []
        for t in tx.list_transactions(probe):
            j = json.loads((t / "journal.json").read_text(encoding="utf-8"))
            out.append({"transaction": t.name, "status": j["status"], "profile": j["profile"],
                        "steps": len(j["steps"])})
        return {"transactions": out}
    if name == "profiles":
        return {"profiles": list_profiles(manifests)}
    raise ToolError(f"unknown tool: {name}")


def handle(msg: dict, probe_factory: Callable, manifests: Path) -> dict | None:
    """One JSON-RPC message in, one response out (None for notifications)."""
    mid, method = msg.get("id"), msg.get("method")
    if mid is None:
        return None  # notifications (e.g. notifications/initialized) need no reply

    def ok(result):
        return {"jsonrpc": "2.0", "id": mid, "result": result}

    if method == "initialize":
        return ok({"protocolVersion": PROTOCOL, "capabilities": {"tools": {}},
                   "serverInfo": {"name": "ushaos", "version": __version__}})
    if method == "ping":
        return ok({})
    if method == "tools/list":
        return ok({"tools": TOOLS})
    if method == "tools/call":
        params = msg.get("params") or {}
        try:
            data = _call(params.get("name", ""), params.get("arguments") or {}, probe_factory(), manifests)
        except ToolError as e:
            return ok({"content": [{"type": "text", "text": str(e)}], "isError": True})
        except Exception as e:  # a failing probe must not take the server down
            return ok({"content": [{"type": "text", "text": f"{type(e).__name__}: {e}"}], "isError": True})
        return ok({"content": [{"type": "text", "text": json.dumps(data, sort_keys=True)}],
                   "structuredContent": data})
    return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"method not found: {method}"}}


def serve(stdin: TextIO, stdout: TextIO, probe_factory: Callable, manifests: Path) -> None:
    for line in stdin:
        if not line.strip():
            continue
        try:
            msg = json.loads(line)
            if not isinstance(msg, dict):
                raise ValueError("not an object")
        except ValueError:
            reply = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "parse error"}}
        else:
            reply = handle(msg, probe_factory, manifests)
        if reply is not None:
            stdout.write(json.dumps(reply) + "\n")
            stdout.flush()
