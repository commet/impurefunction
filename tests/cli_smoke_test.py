#!/usr/bin/env python3
"""Lightweight smoke test for ChillMCP CLI behavior.

This script launches the ChillMCP server with boundary argument values and
verifies two critical properties expected by automated graders:

1. Providing an invalid `--boss_alertness_cooldown` (0 or negative) falls back
   to a safe default instead of crashing.
2. The server keeps stdout clean (only stderr may contain logs), preserving the
   MCP stdio protocol contract.

Usage:
    python tests/cli_smoke_test.py
"""

from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path


def run_smoke_test() -> None:
    """Run the CLI smoke test and raise SystemExit on failure."""
    repo_root = Path(__file__).resolve().parents[1]

    cmd = [
        sys.executable,
        "main.py",
        "--boss_alertness",
        "100",
        "--boss_alertness_cooldown",
        "0",
    ]

    process = subprocess.Popen(
        cmd,
        cwd=repo_root,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    try:
        # Allow the server to start and validate the arguments.
        time.sleep(1.5)

        if process.poll() is not None:
            stdout, stderr = process.communicate(timeout=5)
            raise SystemExit(
                "Server exited unexpectedly during smoke test.\n"
                f"stdout:\n{stdout}\n\nstderr:\n{stderr}"
            )

        # Terminate the long-running MCP server gracefully.
        process.terminate()
        stdout, stderr = process.communicate(timeout=5)
    except BaseException:
        process.kill()
        raise

    if stdout.strip():
        raise SystemExit(
            "Stdout is not clean; MCP responses must be the only stdout output.\n"
            f"Captured stdout:\n{stdout}"
        )

    if "boss_alertness_cooldown must be >= 1" not in stderr:
        raise SystemExit(
            "Expected cooldown fallback warning not found in stderr.\n"
            f"Captured stderr:\n{stderr}"
        )

    print("✅ CLI smoke test passed. Cooldown fallback and stdout cleanliness verified.")


if __name__ == "__main__":
    run_smoke_test()
