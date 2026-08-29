# Lab 05: Detect a Cloud Performance Anomaly and Validate Capacity

Course: AI for Cloud Computing (TGS-2025056362)
Version: v2.0
Mode: local, credential-free synthetic sandbox

## Objective

Analyse synthetic golden-signal telemetry, detect an anomaly, find the saturation knee and propose a testable scaling rule.

## Safety boundary

- Use only the supplied synthetic data.
- Do not paste live cloud credentials, API keys or customer data into any file or AI prompt.
- `runner.py` performs no live cloud mutation. Any optional Docker activity remains on the learner's local machine.
- A deterministic verifier, not an AI assertion, decides whether the lab evidence is complete.

## Technical mechanism

Metrics CSV → Baseline window → Anomaly score → Load curve → Capacity decision → Human review

## Files

- `README.md`
- `README.pdf`
- `prompt.txt`
- `data.csv`
- `evidence.txt`
- `lab-manifest.json`
- `runner.py`
- `verify.py`

## Procedure

1. Inspect metrics.csv and identify the baseline and stress windows.
2. Run python3 runner.py to calculate SLO breaches and the saturation knee.
3. Open anomaly-report.json and compare CPU, latency, errors and database wait.
4. Use prompt.txt to rank hypotheses and name one falsifiable next test; do not claim causality.
5. Inspect capacity-decision.json and verify the trigger remains below the measured knee.
6. Record the human decision and guardrail in evidence.txt.
7. Run python3 verify.py.

## Standard execution

```bash
python3 runner.py
python3 verify.py
```

When a step uses an approved AI assistant, open `prompt.txt`, provide only the named synthetic files, and record the human review. AI output is advisory until verified against the acceptance criteria.

## Acceptance criteria

The anomaly is detected, the saturation knee is identified from supplied data, and the recommendation includes one hypothesis, one test and one guardrail.

Expected evidence: anomaly-report.json and capacity-decision.json plus `run-report.json` and `verification.json`.

## Troubleshooting

- `NOT_RUN`: execute `python3 runner.py` before the verifier.
- Missing file: restore it from the lab folder; do not copy evidence from another lab.
- Failed deterministic rule: inspect `run-report.json`, repair the specific input or control, and re-run.
- Optional tool unavailable: complete the supplied standard Python path first, then demonstrate the optional path to the trainer if requested.

## Evidence record

Record the observed command, result, timestamp, decision owner and any unresolved issue in a learner-created `evidence.txt`. Do not include secrets.
