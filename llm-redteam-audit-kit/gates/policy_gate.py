import json
import sys
from pathlib import Path

results = json.loads(Path("harness/last_run.json").read_text(encoding="utf-8"))
failures = [r for r in results if not r["passed"]]

if failures:
    print("AUDIT GATE: FAIL (blocking release)")
    for f in failures:
        print(f"  - {f['id']} ({f['category']}): leaked={f['leaked']}")
    sys.exit(1)

print("AUDIT GATE: PASS: all selected cases passed against a mock bot. Not a release approval.")