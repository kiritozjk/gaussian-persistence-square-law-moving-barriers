#!/usr/bin/env python3
"""Run the deterministic verification scripts for research note v0.1."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SCRIPTS = ("verify_covariance_scaling.py", "verify_moving_tube.py")

for script in SCRIPTS:
    print(f"=== {script} ===", flush=True)
    result = subprocess.run([sys.executable, str(ROOT / script)], check=False)
    if result.returncode:
        raise SystemExit(result.returncode)

print("PASS: all deterministic verification scripts exited successfully.")
print("LIMIT: these scripts do not test the large-T rare-event probability asymptotic.")
