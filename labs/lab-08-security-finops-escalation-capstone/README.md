# Lab 08: Remediate Security and Cost Risk, Then Escalate the Residual Issue

Course: AI for Cloud Computing (TGS-2025056362)
Version: v2.0
Mode: local, credential-free synthetic sandbox

## Objective

Scan a cloud configuration, prioritise zero-trust and cost findings, apply safe repairs and hand off a residual issue with complete evidence.

## Safety boundary

- Use only the supplied synthetic data.
- Do not paste live cloud credentials, API keys or customer data into any file or AI prompt.
- `runner.py` performs no live cloud mutation. Any optional Docker activity remains on the learner's local machine.
- A deterministic verifier, not an AI assertion, decides whether the lab evidence is complete.

## Technical mechanism

Config inventory → Security policy → Cost anomaly → Repair plan → Post-check → Escalation handoff

## Files

- `README.md`
- `README.pdf`
- `prompt.txt`
- `data.csv`
- `evidence.txt`
- `lab-manifest.json`
- `runner.py`
- `verify.py`
- `cloud-config.json`
- `policy.json`
- `billing.csv`
- `utilisation.csv`
- `escalation.txt`

## Procedure

1. Inspect cloud-config.json, policy.json, billing.csv and utilisation.csv.
2. Run python3 runner.py to generate security findings, the bounded repair plan, post-check and evidence bundle.
3. Review findings.json and map each issue to the applicable policy rule.
4. Use prompt.txt to critique repair-plan.json against exploitability, SLO, recovery and net-benefit constraints.
5. Inspect post-check.json and confirm public access, least privilege, cost and SLO results.
6. Complete escalation.txt for the unresolved cross-account identity dependency.
7. Run python3 verify.py and inspect evidence-bundle.json for files, owner and hash.

## Standard execution

```bash
python3 runner.py
python3 verify.py
```

When a step uses an approved AI assistant, open `prompt.txt`, provide only the named synthetic files, and record the human review. AI output is advisory until verified against the acceptance criteria.

## Acceptance criteria

Public access and excess role scope are removed, the cost action preserves SLO constraints, and the unresolved dependency is escalated with impact, timeline, evidence and owner.

Expected evidence: repair-plan.json, post-check.json, escalation.txt and evidence-bundle.json plus `run-report.json` and `verification.json`.

## Troubleshooting

- `NOT_RUN`: execute `python3 runner.py` before the verifier.
- Missing file: restore it from the lab folder; do not copy evidence from another lab.
- Failed deterministic rule: inspect `run-report.json`, repair the specific input or control, and re-run.
- Optional tool unavailable: complete the supplied standard Python path first, then demonstrate the optional path to the trainer if requested.

## Evidence record

Record the observed command, result, timestamp, decision owner and any unresolved issue in a learner-created `evidence.txt`. Do not include secrets.
