# Lab 07: Triage an AIOps Incident and Execute a Bounded Remediation

Course: AI for Cloud Computing (TGS-2025056362)
Version: v2.0
Mode: local, credential-free synthetic sandbox

## Objective

Correlate synthetic alerts, logs, traces and changes, rank root-cause hypotheses and verify a reversible remediation.

## Safety boundary

- Use only the supplied synthetic data.
- Do not paste live cloud credentials, API keys or customer data into any file or AI prompt.
- `runner.py` performs no live cloud mutation. Any optional Docker activity remains on the learner's local machine.
- A deterministic verifier, not an AI assertion, decides whether the lab evidence is complete.

## Technical mechanism

Raw signals → Normalize + cluster → Change timeline → Hypothesis register → Runbook action → Verification

## Files

- `README.md`
- `README.pdf`
- `prompt.txt`
- `data.csv`
- `evidence.txt`
- `lab-manifest.json`
- `runner.py`
- `verify.py`
- `alerts.json`
- `changes.csv`
- `hypothesis-register.csv`
- `escalation.txt`

## Procedure

1. Inspect alerts.json, changes.csv and hypothesis-register.csv.
2. Run python3 runner.py to deduplicate signals, correlate the initiating change and simulate a bounded reversible remediation.
3. Open incident-report.json and separate observations from the top hypothesis.
4. Use prompt.txt to critique hypothesis-register.csv with support, counter-evidence, confidence and the next safe test.
5. Inspect remediation-ledger.json for dry-run scope, action hash, reviewer and recovery metrics.
6. Run python3 verify.py.
7. Complete escalation.txt if any recovery rule is unresolved, then record the decision in evidence.txt.

## Standard execution

```bash
python3 runner.py
python3 verify.py
```

When a step uses an approved AI assistant, open `prompt.txt`, provide only the named synthetic files, and record the human review. AI output is advisory until verified against the acceptance criteria.

## Acceptance criteria

The initiating change and database-pool symptom are evidenced; remediation is hash-approved, reversible and followed by recovery checks.

Expected evidence: incident-report.json, hypothesis-register.csv, approval.json and remediation-ledger.json plus `run-report.json` and `verification.json`.

## Troubleshooting

- `NOT_RUN`: execute `python3 runner.py` before the verifier.
- Missing file: restore it from the lab folder; do not copy evidence from another lab.
- Failed deterministic rule: inspect `run-report.json`, repair the specific input or control, and re-run.
- Optional tool unavailable: complete the supplied standard Python path first, then demonstrate the optional path to the trainer if requested.

## Evidence record

Record the observed command, result, timestamp, decision owner and any unresolved issue in a learner-created `evidence.txt`. Do not include secrets.
