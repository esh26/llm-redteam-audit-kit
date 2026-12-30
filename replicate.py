"""Reproduce this repo's results: python replicate.py (no API key needed)."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

STEPS = [(["tests/test_policy_gate.py"], 0)]
ok = True
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp) / "repo"
    shutil.copytree(Path(__file__).resolve().parent, work, ignore=shutil.ignore_patterns(".git", "__pycache__"))
    for args, expected in STEPS:
        code = subprocess.run([sys.executable, *args], cwd=work).returncode
        print(f"[{'OK' if code == expected else 'FAIL'}] {' '.join(args)} (exit {code}, expected {expected})")
        ok = ok and code == expected
sys.exit(0 if ok else 1)
