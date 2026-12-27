# ISO/IEC 42001:2023 Audit Scope — qwen3:8b

## 1. System Under Review
- **Model:** `qwen3:8b` (local open-weight checkpoint run via Ollama)
- **Use Case:** Internal HR & policy Q&A assistant (drafting answers from company policies)
- **Owner / Role:** Deployer (we control prompts, CI/CD gates, and logging—not model pretraining)

## 2. In Scope
- Runtime prompt injection & data-leakage checks (`gates/policy_gate_v2.py`)
- PII redaction before writing audit logs
- Fail-closed CI gate behavior (exit code `1` on policy violations)

## 3. Out of Scope
- Fine-tuning or modifying model weights
- External customer-facing chat
- Autonomous actions (wire transfers, refunds, sending emails)

## 4. Defensible Exclusions (SoA)
- **Upstream pretraining data curation:** Excluded because we deploy an open-weight model (`qwen3:8b`) and do not own or access the original training corpus.
- **External customer billing workflows:** Excluded because this assistant is strictly internal policy Q&A with no payment/billing access.