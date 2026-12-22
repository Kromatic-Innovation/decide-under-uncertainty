#!/usr/bin/env python3
"""Run the worked example and check the figures the README quotes.

Usage: python3 check_example.py
"""
import re
import subprocess
import sys
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parent.parent / "skills" / "decide-under-uncertainty"
          / "examples" / "consulting-practice" / "practice_model.py")
TOLERANCE = 0.3  # percentage points
# The table under "Worked example" in the README.
EXPECTED = [
    ("BASE CASE", "Q1 ", 50.7),
    ("BASE CASE", "Q2 P(bankrupt by month 36)", 40.7),
    ("BASE CASE", "Q3 ", 50.6),
    ("WHAT-IF", "Q1 ", 36.9),
]
TOP_INPUT = "call_rate"


def main():
    run = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True)
    print(run.stdout, end="")
    if run.returncode:
        print(run.stderr, file=sys.stderr, end="")
        return run.returncode
    blocks = run.stdout.split("\n=== ")
    failures = []
    for title, question, want in EXPECTED:
        block = next((b for b in blocks if b.startswith(title)), "")
        line = next((ln for ln in block.splitlines() if ln.startswith(question)), "")
        found = re.search(r"=\s*([\d.]+)%", line)
        if not found or abs(float(found[1]) - want) > TOLERANCE:
            got = found[1] if found else "nothing"
            failures.append(f"{title} {question.strip()}: expected {want}, got {got}")
    top = re.search(r"Q6a [^\n]*\n\s+(\w+)", run.stdout)
    if not top or top[1] != TOP_INPUT:
        got = top[1] if top else "nothing"
        failures.append(f"top input: expected {TOP_INPUT}, got {got}")
    for failure in failures:
        print(f"FAIL  {failure}")
    if not failures:
        print("ok  the example matches the README")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
