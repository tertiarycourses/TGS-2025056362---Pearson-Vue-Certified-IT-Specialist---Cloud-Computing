# Lab 04: Run Database Migration and Integrity Tests

Course: AI for Cloud Computing (TGS-2025056362)
Version: v2.0
Mode: local, credential-free synthetic sandbox

## Objective

Apply and roll back a SQLite schema migration while proving counts, constraints, checksums and application compatibility.

## Safety boundary

- Use only the supplied synthetic data.
- Do not paste live cloud credentials, API keys or customer data into any file or AI prompt.
- `runner.py` performs no live cloud mutation. Any optional Docker activity remains on the learner's local machine.
- A deterministic verifier, not an AI assertion, decides whether the lab evidence is complete.

## Technical mechanism

Seed database → Snapshot → Forward migration → Integrity tests → Rollback → Reconcile

## Files

- `README.md`
- `README.pdf`
- `prompt.txt`
- `data.csv`
- `evidence.txt`
- `lab-manifest.json`
- `runner.py`
- `verify.py`
- `migration.sql`
- `rollback.sql`
- `old_query.sql`

## Procedure

1. Read migration.sql, rollback.sql and old_query.sql; predict backward-compatibility and data-loss risks.
2. Run python3 runner.py to create cloud_lab.db, apply the migration, execute integrity checks and rehearse rollback.
3. Inspect test-results.json for schema, row-count, business-total and rollback results.
4. Open cloud_lab.db with an approved SQLite tool and run old_query.sql if directed by the trainer.
5. Compare every observed result with the acceptance rule; do not accept application success alone.
6. Run python3 verify.py.
7. Record the baseline, observed values and any residual risk in evidence.txt.

## Standard execution

```bash
python3 runner.py
python3 verify.py
```

When a step uses an approved AI assistant, open `prompt.txt`, provide only the named synthetic files, and record the human review. AI output is advisory until verified against the acceptance criteria.

## Acceptance criteria

Forward and rollback paths pass; business totals and record checksums show zero unexplained variance; the old query remains compatible.

Expected evidence: cloud_lab.db, test-results.json and evidence.txt plus `run-report.json` and `verification.json`.

## Troubleshooting

- `NOT_RUN`: execute `python3 runner.py` before the verifier.
- Missing file: restore it from the lab folder; do not copy evidence from another lab.
- Failed deterministic rule: inspect `run-report.json`, repair the specific input or control, and re-run.
- Optional tool unavailable: complete the supplied standard Python path first, then demonstrate the optional path to the trainer if requested.

## Evidence record

Record the observed command, result, timestamp, decision owner and any unresolved issue in a learner-created `evidence.txt`. Do not include secrets.
