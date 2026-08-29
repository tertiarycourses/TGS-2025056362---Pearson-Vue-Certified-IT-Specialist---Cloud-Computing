# Lab 01: Turn Requirements into a Tested Cloud Architecture

Course: AI for Cloud Computing (TGS-2025056362)
Version: v2.0
Mode: local, credential-free synthetic sandbox

## Objective

Use a bounded AI prompt and decision matrix to map user needs to service, deployment, security, recovery and cost choices.

## Safety boundary

- Use only the supplied synthetic data.
- Do not paste live cloud credentials, API keys or customer data into any file or AI prompt.
- `runner.py` performs no live cloud mutation. Any optional Docker activity remains on the learner's local machine.
- A deterministic verifier, not an AI assertion, decides whether the lab evidence is complete.

## Technical mechanism

Requirements → Constraint parser → AI proposal → Decision matrix → Human review → ADR + tests

## Files

- `README.md`
- `README.pdf`
- `prompt.txt`
- `data.csv`
- `evidence.txt`
- `lab-manifest.json`
- `runner.py`
- `verify.py`
- `decision-matrix.csv`
- `architecture-template.json`

## Procedure

1. Inspect requirements.csv and identify must/should/could priorities.
2. Run python3 runner.py and repair any reported missing owner or metric field.
3. Use prompt.txt with an approved AI assistant and provide only the synthetic requirements.
4. Review the scored IaaS, PaaS and SaaS alternatives in decision-matrix.csv.
5. Inspect architecture.json and trace each mandatory requirement to one component and test.
6. Run python3 verify.py and review any failed acceptance rule.
7. Record the human decision and unresolved assumptions in evidence.txt.

## Standard execution

```bash
python3 runner.py
python3 verify.py
```

When a step uses an approved AI assistant, open `prompt.txt`, provide only the named synthetic files, and record the human review. AI output is advisory until verified against the acceptance criteria.

## Acceptance criteria

All mandatory requirements map to one component and one verification test; no unapproved assumption remains hidden.

Expected evidence: architecture.json, decision-matrix.csv and evidence.txt plus `run-report.json` and `verification.json`.

## Troubleshooting

- `NOT_RUN`: execute `python3 runner.py` before the verifier.
- Missing file: restore it from the lab folder; do not copy evidence from another lab.
- Failed deterministic rule: inspect `run-report.json`, repair the specific input or control, and re-run.
- Optional tool unavailable: complete the supplied standard Python path first, then demonstrate the optional path to the trainer if requested.

## Evidence record

Record the observed command, result, timestamp, decision owner and any unresolved issue in a learner-created `evidence.txt`. Do not include secrets.
