"""Run every figure script under ``figures/`` in turn.

    uv run python make_all.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
    scripts = sorted(ROOT.glob("figures/*/make_*.py"))
    if not scripts:
        print("No figure scripts found.")
        return
    for script in scripts:
        print(f"\n=== {script.relative_to(ROOT)} ===")
        subprocess.run([sys.executable, str(script)], check=True)
    print(f"\nDone -- {len(scripts)} figure(s) built.")


if __name__ == "__main__":
    main()
