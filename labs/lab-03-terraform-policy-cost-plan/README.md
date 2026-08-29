# Lab 03: Validate an Infrastructure-as-Code Plan with Policy and Cost Gates

Course: AI for Cloud Computing (TGS-2025056362)
Version: v2.0
Mode: local, credential-free synthetic sandbox

## Objective

Generate a local Terraform plan, scan security and tagging rules, and compare cost-aware architecture alternatives.

## Safety boundary

- Use only the supplied synthetic data.
- Do not paste live cloud credentials, API keys or customer data into any file or AI prompt.
- `runner.py` performs no live cloud mutation. Any optional Docker activity remains on the learner's local machine.
- A deterministic verifier, not an AI assertion, decides whether the lab evidence is complete.

## Technical mechanism

Terraform files → Static validation → Plan JSON → Policy gate → Cost model → Approval hash

## Files

- `README.md`
- `README.pdf`
- `prompt.txt`
- `data.csv`
- `evidence.txt`
- `lab-manifest.json`
- `runner.py`
- `verify.py`
- `main.tf`
- `policy.json`
- `plan-input.json`
- `cost-model.csv`

## Procedure

1. Inspect main.tf and policy.json; the configuration uses terraform_data only.
2. Run terraform fmt -check and terraform validate when Terraform is installed.
3. Run python3 runner.py to produce deterministic plan.json without cloud access.
4. Inspect policy-report.json and trace each finding to policy.json.
5. Review cost-model.csv and confirm the selected option stays within the cost ceiling and availability requirement.
6. Confirm approval.json contains the current plan hash and reviewer decision.
7. Run python3 verify.py to prove policy, cost and approval evidence is complete.

## Standard execution

```bash
python3 runner.py
python3 verify.py
```

When a step uses an approved AI assistant, open `prompt.txt`, provide only the named synthetic files, and record the human review. AI output is advisory until verified against the acceptance criteria.

## Acceptance criteria

The selected plan passes policy, stays within the cost ceiling, preserves the availability requirement and carries a reviewer-bound hash.

Expected evidence: plan.json, policy-report.json, cost-model.csv and approval.json plus `run-report.json` and `verification.json`.

## Troubleshooting

- `NOT_RUN`: execute `python3 runner.py` before the verifier.
- Missing file: restore it from the lab folder; do not copy evidence from another lab.
- Failed deterministic rule: inspect `run-report.json`, repair the specific input or control, and re-run.
- Optional tool unavailable: complete the supplied standard Python path first, then demonstrate the optional path to the trainer if requested.

## Evidence record

Record the observed command, result, timestamp, decision owner and any unresolved issue in a learner-created `evidence.txt`. Do not include secrets.
