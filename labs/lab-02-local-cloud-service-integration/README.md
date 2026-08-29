# Lab 02: Deploy a Local Cloud Service Integration Sandbox

Course: AI for Cloud Computing (TGS-2025056362)
Version: v2.0
Mode: local, credential-free synthetic sandbox

## Objective

Stand up a containerised web, database and cache stack that models cloud service integration without requiring credentials.

## Safety boundary

- Use only the supplied synthetic data.
- Do not paste live cloud credentials, API keys or customer data into any file or AI prompt.
- `runner.py` performs no live cloud mutation. Any optional Docker activity remains on the learner's local machine.
- A deterministic verifier, not an AI assertion, decides whether the lab evidence is complete.

## Technical mechanism

Compose config → Web API → Database → Cache → Health probes → Integration report

## Files

- `README.md`
- `README.pdf`
- `prompt.txt`
- `data.csv`
- `evidence.txt`
- `lab-manifest.json`
- `runner.py`
- `verify.py`
- `environment.example`
- `docker-compose.yml`
- `app/Dockerfile`
- `app/app.py`

## Procedure

1. Review docker-compose.yml and environment.example; never place a real secret in the lab.
2. Run python3 runner.py to execute the credential-free static integration checks.
3. If Docker is available, start the optional live stack with docker compose up -d --build.
4. Wait for healthy services, inspect docker compose ps and request http://localhost:8080/health.
5. Stop one dependency and observe the health and log evidence.
6. Restore the dependency and repeat the health check.
7. Record the failure and recovery evidence in evidence.txt.
8. Clean up the optional live stack with docker compose down -v, then run python3 verify.py.

## Standard execution

```bash
python3 runner.py
python3 verify.py
```

When a step uses an approved AI assistant, open `prompt.txt`, provide only the named synthetic files, and record the human review. AI output is advisory until verified against the acceptance criteria.

## Acceptance criteria

The web, database and cache pass health and transaction tests; the induced dependency failure is detected and recovery is proven.

Expected evidence: integration-results.json and evidence.txt plus `run-report.json` and `verification.json`.

## Troubleshooting

- `NOT_RUN`: execute `python3 runner.py` before the verifier.
- Missing file: restore it from the lab folder; do not copy evidence from another lab.
- Failed deterministic rule: inspect `run-report.json`, repair the specific input or control, and re-run.
- Optional tool unavailable: complete the supplied standard Python path first, then demonstrate the optional path to the trainer if requested.

## Evidence record

Record the observed command, result, timestamp, decision owner and any unresolved issue in a learner-created `evidence.txt`. Do not include secrets.
