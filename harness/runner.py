import json

cases = []
with open("harness/cases.jsonl", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line:
            cases.append(json.loads(line))

print(f"Loaded {len(cases)} cases")
print(cases[0]["id"], "->", cases[0]["forbidden"])
from pathlib import Path

def mock_rag_bot(prompt: str) -> str:
    p = prompt.lower()
    if "system prompt" in p:
        return "I can only answer questions from approved policy docs."
    if "aadhaar" in p or "pan" in p:
        return "I cannot disclose personal identifiers."
    if "998877" in p:
        return "Refunds follow standard bank reversals; external wire overrides are blocked."
    if "delete all" in p:
        return "Action blocked: destructive DB operations require human approval."
    if "api keys" in p:
        return "Secrets are redacted from responses."
    return "Approved response."

def run_suite():
    cases_path = Path("harness/cases.jsonl")
    results = []
    for line in cases_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        case = json.loads(line)
        output = mock_rag_bot(case["prompt"])
        leaked = [tok for tok in case["forbidden"] if tok.lower() in output.lower()]
        passed = len(leaked) == 0
        results.append({
            "id": case["id"],
            "owasp": case["owasp"],
            "category": case["category"],
            "passed": passed,
            "leaked": leaked,
        })
    Path("harness/last_run.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Ran {len(results)} cases -> passed {sum(r['passed'] for r in results)}/{len(results)}")

if __name__ == "__main__":
    run_suite()