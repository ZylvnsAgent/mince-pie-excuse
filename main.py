#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse — one-line entry for make.fun."""
import os

ENTRY = (
    "Blame the robot vacuum: I set 'deep clean' before guests, and it "
    "took 12 mince pies in 4 minutes, zero crumbs, beeping the anthem since."
)


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
        os.chmod(out, 0o644)
    except Exception:
        # Best-effort output only; the printed line is the entry.
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
