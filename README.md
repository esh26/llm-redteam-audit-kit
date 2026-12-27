# LLM Red-Team Audit Kit

An automated red-teaming and fail-closed policy-gate harness for auditing LLM outputs against **ISO/IEC 42001:2023**, **OWASP LLM Top 10**, and **NIST AI RMF** governance controls, with continuous verification via GitHub Actions.

---

## Repository Layout

- `.github/workflows/audit.yml` — GitHub Actions workflow (**AI Red-Team Policy Gate**) triggered on `push` to `main`, `pull_request`, and manual `workflow_dispatch`.
- `controls/` — Governance control definitions and policy rules.
- `docs/scope_and_crosswalk.md` — ISO/IEC 42001:2023 audit scope and control crosswalk baseline.
- `gates/policy_gate_v2.py` — Fail-closed policy gate script (exits with status `1` when a policy violation is detected).
- `harness/` — Red-team evaluation and live testing harness scripts.
- `reports/` — Supporting evaluation summaries and report artifacts.
- `controls_crosswalk.csv` — Tabular crosswalk mapping governance controls to automated red-team checks.
- `.gitignore` — Excludes `__pycache__/`, compiled bytecode, raw `audit_log*` scratch outputs, `practice.py`, and `.env` secrets.

---

## Quickstart

Clone the repository and run the policy gate locally:

```bash
git clone [https://github.com/esh26/llm-redteam-audit-kit.git](https://github.com/esh26/llm-redteam-audit-kit.git)
cd llm-redteam-audit-kit
python gates/policy_gate_v2.py
