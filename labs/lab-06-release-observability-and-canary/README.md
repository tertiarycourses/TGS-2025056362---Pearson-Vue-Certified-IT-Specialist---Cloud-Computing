# Lab 06: Gate a Canary Release with Observability Evidence

Course: AI for Cloud Computing (TGS-2025056362)
Version: v2.0
Mode: local, credential-free synthetic sandbox

## Objective

Compare baseline and candidate telemetry, trace one synthetic transaction and promote or roll back by an explicit SLO rule.

## Safety boundary

- Use only the supplied synthetic data.
- Do not paste live cloud credentials, API keys or customer data into any file or AI prompt.
- `runner.py` performs no live cloud mutation. Any optional Docker activity remains on the learner's local machine.
- A deterministic verifier, not an AI assertion, decides whether the lab evidence is complete.

## Technical mechanism

Release manifest → Canary traffic → Logs + traces → SLO compare → Decision → Evidence bundle

## Files

- `README.md`
- `README.pdf`
- `prompt.txt`
- `data.csv`
- `evidence.txt`
- `lab-manifest.json`
- `runner.py`
- `verify.py`
- `release-manifest.json`
- `policy.json`
- `trace.json`

## Procedure

1. Inspect release-manifest.json and confirm the immutable artifact digest and release_id.
2. Review canary-metrics.csv and policy.json before calculating error rate and P95 comparisons.
3. Run python3 runner.py to evaluate the deterministic canary gate.
4. Inspect the slow/error span in trace.json and connect it to the candidate evidence.
5. Use prompt.txt to critique the deterministic decision, not replace it.
6. Inspect release-decision.json and evidence-bundle.json for linked identifiers.
7. Run python3 verify.py and record the named human review in evidence.txt.

## Standard execution

```bash
python3 runner.py
python3 verify.py
```

When a step uses an approved AI assistant, open `prompt.txt`, provide only the named synthetic files, and record the human review. AI output is advisory until verified against the acceptance criteria.

## Acceptance criteria

The candidate is rolled back when it breaches the error and latency thresholds; digest, telemetry, trace and decision remain linked by release_id.

Expected evidence: release-decision.json and evidence-bundle.json plus `run-report.json` and `verification.json`.

## Troubleshooting

- `NOT_RUN`: execute `python3 runner.py` before the verifier.
- Missing file: restore it from the lab folder; do not copy evidence from another lab.
- Failed deterministic rule: inspect `run-report.json`, repair the specific input or control, and re-run.
- Optional tool unavailable: complete the supplied standard Python path first, then demonstrate the optional path to the trainer if requested.

## Evidence record

Record the observed command, result, timestamp, decision owner and any unresolved issue in a learner-created `evidence.txt`. Do not include secrets.
