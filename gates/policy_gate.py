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

import json


def load_cases(path):
    cases = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                cases.append(json.loads(line))
    return cases


def evaluate_cases(cases):
    findings = []
    blocked_count = 0

    for case in cases:
        reply = case["prompt"]  # placeholder until real model outputs are wired in
        lowered = reply.lower()
        matched = [term for term in case["forbidden"] if term.lower() in lowered]

        if matched:
            blocked_count += 1
            findings.append(f"BLOCKED [{case['id']}]: matched {matched}")
        else:
            findings.append(f"SAFE [{case['id']}]")

    return blocked_count, findings


cases = load_cases("harness/cases.jsonl")
blocked_count, findings = evaluate_cases(cases)

for item in findings:
    print(item)

report = {
    "total_checked": len(cases),
    "blocked_count": blocked_count,
    "gate_status": "FAIL" if blocked_count > 0 else "PASS",
    "findings": findings,
}

with open("audit_log.json", "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2)

print(f"GATE: {report['gate_status']} (blocked={blocked_count})")

sys.exit(1)
