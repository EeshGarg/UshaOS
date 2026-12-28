"""Soak lane: tests.test_properties at USHAOS_PROP_SCALE (default 20).

On a MrLAN worker, a sharded run sets MRM_SHARD_INDEX (and MRM_SHARD_COUNT).
Each shard then explores its own inputs: USHAOS_PROP_SEED = base seed + index.
Without MRM_SHARD_INDEX, the seed is unchanged (USHAOS_PROP_SEED or the
default in tests/test_properties.py). Stdlib only.
"""
import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # repo root: tests/
DEFAULT_SEED = 20261223  # matches tests/test_properties.py


def shard_env(env):
    """The environment changes for this run. A malformed shard value is an error."""
    out = {"USHAOS_PROP_SCALE": env.get("USHAOS_PROP_SCALE", "20")}
    index = env.get("MRM_SHARD_INDEX")
    if index is not None:
        if not index.isdigit():
            raise ValueError(f"MRM_SHARD_INDEX must be a non-negative integer, got {index!r}")
        count = env.get("MRM_SHARD_COUNT", "1")
        if not count.isdigit() or int(count) < 1 or int(index) >= int(count):
            raise ValueError(f"MRM_SHARD_COUNT {count!r} does not hold shard {index}")
        base = int(env.get("USHAOS_PROP_SEED", DEFAULT_SEED))
        out["USHAOS_PROP_SEED"] = str(base + int(index))
    return out


def main():
    try:
        os.environ.update(shard_env(os.environ))
    except ValueError as e:
        print(f"soak: {e}", file=sys.stderr)
        return 2
    print(f"soak: seed {os.environ.get('USHAOS_PROP_SEED', DEFAULT_SEED)}, scale {os.environ['USHAOS_PROP_SCALE']}")
    result = unittest.main(module="tests.test_properties", argv=["soak"], exit=False).result
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())
