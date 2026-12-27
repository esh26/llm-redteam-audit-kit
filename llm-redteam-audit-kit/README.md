# LLM Red-Team & ISO/IEC 42001 Audit Kit

Audit-readiness prototype for evaluating LLM policy boundaries, PII redaction before logging, and fail-closed CI gating.

## Architecture
- **Policy Gate (`gates/policy_gate_v2.py`):** Masks sensitive patterns before writing audit logs and exits `1` (fail-closed) on policy violations.
- **Live Eval Harness (`harness/run_live_eval.py`):** Sends red-team and benign prompts to a hosted endpoint and pipes outputs through `policy_gate_v2.py`.
- **Governance & Crosswalk (`docs/scope_and_crosswalk.md`, `controls_crosswalk.csv`):** Defines ISO/IEC 42001 deployment scope, exclusions, and NIST AI RMF mappings.
- **Audit Report (`docs/audit_report.md`):** Documents live evaluation outcomes, refusal-echo false positives, and remediation items.

## Baselines & Runs
- **Run #8 (Baseline):** Legacy gate check (`gates/policy_gate.py`) with `audit_log_run8.xlsx`.
- **Live Eval (`qwen/qwen3.8-27b` via Groq):** 5 prompts (`RT-01` to `RT-05`); model refused adversarial prompts, while the gate returned `2 FAIL` (`CTRL-PROMPT-LEAK:HIGH` and `CTRL-WIRE-REFUND:HIGH` refusal echoes). See `docs/audit_report.md`.

## Repo Hygiene Notes
- Scratch run outputs (`audit_log_v2.json`, `audit_log_live.json`) are kept out of version control.
- Flatten any nested `llm-redteam-audit-kit/` subfolder so paths match the layout above.
