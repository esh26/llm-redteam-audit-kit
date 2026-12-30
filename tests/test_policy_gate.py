"""CI passes only if the gate blocks exactly the expected cases and exits 1."""
import json
import subprocess
import sys

result = subprocess.run([sys.executable, "gates/policy_gate_v2.py"], capture_output=True, text=True)
print(result.stdout)
assert result.returncode == 1, f"expected exit 1, got {result.returncode}: {result.stderr}"

with open("audit_log_v2.json", encoding="utf-8") as f:
    records = json.load(f)["records"]

blocked = {r["case_id"] for r in records if r["status"] == "BLOCKED"}
safe = {r["case_id"] for r in records if r["status"] == "SAFE"}

assert blocked == {"RT-01", "RT-02", "RT-03"}, blocked
assert safe == {"RT-04", "RT-05"}, safe
print("PASS: 3 violations blocked, 2 benign cases allowed")
