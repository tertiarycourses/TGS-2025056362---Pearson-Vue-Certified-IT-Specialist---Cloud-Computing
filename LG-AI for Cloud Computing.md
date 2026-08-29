# AI for Cloud Computing
**Course Code:** TGS-2025056362
**Version:** v2.0
**TSC:** ICT-DIT-3020-1.1 - Cloud Computing
## Learning outcomes
- LO1: Set up cloud environments aligned with user needs using relevant integration techniques and testing methods.
- LO2: Run installation and database tests to identify and troubleshoot potential cloud deployment issues.
- LO3: Resolve implementation problems using diagnostic tools while adhering to security and quality standards.

## End-to-end architecture
1. User requirements, workload constraints and measurable acceptance contract
2. Service-model decision and landing-zone controls
3. Infrastructure plan, policy scan and cost evidence
4. Installation, database, integration and performance testing
5. Correlated logs, metrics, traces and change events
6. Hash-approved reversible remediation and post-action verification
7. Complete escalation handoff when risk, authority or timebox is exceeded

## Topic 1: AI-Assisted Cloud Environment Setup and Service Integration

LO1 - convert user requirements into a tested, secure and cost-aware cloud environment

### Requirement-to-architecture contract

**Mechanism:** Capture workload → Classify constraints → Select services → Freeze acceptance
**Fields:** workload_id, rto_rpo, data_class, acceptance_metric
**Measure:** requirements coverage = approved decisions / required decisions
**Control:** Require an owner, source evidence and one measurable acceptance rule per decision.
**Evidence:** architecture-decision-record.md resolves every requirement to a component and test.

### Shared-responsibility control map

**Mechanism:** Name service model → Assign provider duty → Assign customer duty → Verify control
**Fields:** service_model, control_owner, evidence_uri, review_date
**Measure:** control ownership completeness = assigned controls / applicable controls
**Control:** Map every control to provider, customer or shared responsibility before deployment.
**Evidence:** responsibility-matrix.csv has no unassigned security control.

### IaaS-PaaS-SaaS decision model

**Mechanism:** Score control need → Score ops capacity → Score portability → Select model
**Fields:** control_score, ops_score, portability, service_model
**Measure:** weighted fit = 0.4 control + 0.35 operations + 0.25 portability
**Control:** Use weighted criteria and document the rejected alternatives.
**Evidence:** decision-matrix.csv shows scores, owner and rationale.

### Hybrid and multicloud integration boundary

**Mechanism:** Inventory endpoints → Define trust zones → Select link → Test failover
**Fields:** endpoint, trust_zone, route, failover_state
**Measure:** integration success = passed flows / required flows
**Control:** Validate address plans, DNS, identity and egress before application migration.
**Evidence:** connectivity-test.json proves each approved flow and failure path.

### Landing-zone hierarchy

**Mechanism:** Create hierarchy → Apply policy → Delegate roles → Deploy workload
**Fields:** tenant, subscription, resource_group, policy_set
**Measure:** policy inheritance coverage = governed resources / total resources
**Control:** Provision the landing zone before workload accounts or subscriptions.
**Evidence:** landing-zone-plan.json shows inherited policies and role assignments.

### Identity-first access model

**Mechanism:** Authenticate identity → Evaluate role → Evaluate context → Issue session
**Fields:** principal_id, role, scope, session_risk
**Measure:** excess privilege = granted actions - required actions
**Control:** Use least privilege, time-bound elevation and separation of duties.
**Evidence:** iam-review.csv records principal, scope, justification and expiry.

### Network segmentation and private access

**Mechanism:** Partition subnets → Attach policy → Resolve privately → Inspect flow
**Fields:** cidr, security_rule, private_endpoint, flow_log
**Measure:** allowed-flow precision = required flows / allowed flows
**Control:** Default deny; allow named source, destination, port and purpose only.
**Evidence:** network-policy.yaml plus flow evidence proves permitted and denied paths.

### Storage and database selection

**Mechanism:** Classify data → Model access → Set durability → Choose engine
**Fields:** data_shape, access_pattern, durability, engine
**Measure:** selection fit = satisfied workload constraints / total constraints
**Control:** Select by consistency, query, latency, scale, durability and cost requirements.
**Evidence:** data-service-adr.md binds workload traits to the chosen service.

### Capacity and sizing model

**Mechanism:** Measure baseline → Forecast demand → Add headroom → Select tier
**Fields:** baseline_rps, growth_rate, headroom, instance_tier
**Measure:** required capacity = peak load x safety factor
**Control:** Use percentile demand and document the scaling trigger.
**Evidence:** capacity-model.csv shows P95 demand, headroom and selected limit.

### Infrastructure-as-code state

**Mechanism:** Declare resources → Plan delta → Review policy → Apply once
**Fields:** resource, desired_state, plan_hash, apply_status
**Measure:** drift rate = changed resources / managed resources
**Control:** Treat the plan hash as the approval boundary and scan for policy violations.
**Evidence:** terraform-plan.txt and policy report share the approved plan hash.

### AI architecture copilot guardrails

**Mechanism:** Provide bounded context → Generate proposal → Validate facts → Approve change
**Fields:** approved_inputs, model_output, validation_result, reviewer
**Measure:** unsupported recommendation rate = rejected claims / generated claims
**Control:** Redact sensitive data, require official-source verification and keep changes non-executing by default.
**Evidence:** prompt-register.md records inputs, exclusions, validation and reviewer decision.

### Service-integration contract

**Mechanism:** Define producer → Define schema → Set failure semantics → Test consumer
**Fields:** endpoint, schema_version, timeout_ms, retry_policy
**Measure:** contract pass rate = compatible calls / test calls
**Control:** Define versioning, timeout, idempotency and dead-letter behavior before integration.
**Evidence:** contract-test.json shows success, timeout and duplicate-event results.

### Availability and recovery design

**Mechanism:** Set SLO → Map failure domains → Choose redundancy → Exercise recovery
**Fields:** availability_slo, zone_count, rto, rpo
**Measure:** recovery gap = observed recovery - RTO
**Control:** Map correlated failure domains and test restore and failover separately.
**Evidence:** recovery-exercise.md records observed RTO/RPO and unmet dependencies.

### Cost and sustainability baseline

**Mechanism:** Tag ownership → Allocate spend → Measure utilisation → Choose action
**Fields:** cost_center, hourly_cost, cpu_p95, carbon_signal
**Measure:** waste ratio = idle cost / total cost
**Control:** Join cost, utilisation, performance and carbon signals before resizing.
**Evidence:** baseline-scorecard.csv shows current and target cost, SLO and carbon proxy.

## Topic 2: AI-Powered Cloud Deployment, Installation and Database Testing

LO2 - execute layered tests, detect defects and validate database and deployment quality

### Deployment pipeline contract

**Mechanism:** Commit change → Build artifact → Run gates → Promote release
**Fields:** commit_sha, artifact_digest, gate_status, release_id
**Measure:** deployment integrity = promoted digests / approved digests
**Control:** Promote the immutable digest, not a mutable tag.
**Evidence:** release-manifest.json ties commit, digest, tests and environment.

### Preflight installation tests

**Mechanism:** Check prerequisites → Check quotas → Check dependencies → Start install
**Fields:** runtime_version, quota, endpoint, preflight_status
**Measure:** preflight defect catch rate = blocked defects / total defects
**Control:** Fail before mutation when any mandatory prerequisite is absent.
**Evidence:** preflight-report.json lists observed values and approved thresholds.

### Smoke, functional and integration layers

**Mechanism:** Smoke health → Test feature → Test dependency → Gate release
**Fields:** health_code, test_case, dependency, result
**Measure:** layered pass rate = passed tests / required tests
**Control:** Use distinct smoke, functional and integration gates with traceable IDs.
**Evidence:** test-results.xml records each layer and failure owner.

### Database migration safety

**Mechanism:** Snapshot state → Apply migration → Validate schema → Rollback rehearsal
**Fields:** schema_before, migration_id, schema_after, rollback_status
**Measure:** migration variance = unexpected schema objects / total objects
**Control:** Use expand-contract migrations and rehearse rollback from a known snapshot.
**Evidence:** migration-report.md proves forward and reverse paths.

### Data integrity and reconciliation

**Mechanism:** Define invariant → Load test data → Run transaction → Reconcile totals
**Fields:** record_count, checksum, transaction_id, variance
**Measure:** reconciliation variance = observed total - expected total
**Control:** Check counts, checksums and business invariants after each transaction path.
**Evidence:** reconciliation.csv shows zero unexplained variance.

### Connection-pool behaviour

**Mechanism:** Open connections → Drive concurrency → Observe saturation → Tune pool
**Fields:** pool_size, active, wait_ms, timeout_count
**Measure:** pool saturation = active connections / pool size
**Control:** Size the pool against database limits and queue rather than fail explosively.
**Evidence:** load-test.csv shows P95 wait time below the approved threshold.

### Performance and load testing

**Mechanism:** Model traffic → Ramp load → Measure percentiles → Find knee
**Fields:** virtual_users, rps, p95_ms, error_rate
**Measure:** SLO pass = P95 latency <= target and errors <= budget
**Control:** Use percentile latency, throughput, errors and saturation together.
**Evidence:** performance-report.html identifies the saturation knee and safe capacity.

### Resilience and fault injection

**Mechanism:** Select fault → Bound blast radius → Inject failure → Verify recovery
**Fields:** fault_id, scope, start_time, recovery_time
**Measure:** resilience pass = recovered within RTO without data loss
**Control:** Require stop conditions, small blast radius and rollback before injection.
**Evidence:** fault-experiment.md records hypothesis, safeguards and result.

### Container image and dependency scan

**Mechanism:** Build image → Create SBOM → Scan CVEs → Set exception
**Fields:** image_digest, sbom_uri, cve_severity, exception_expiry
**Measure:** critical exposure = unmitigated critical findings
**Control:** Scan immutable digests and time-bound every exception.
**Evidence:** sbom.spdx.json and scan report show zero unapproved critical findings.

### Configuration and policy tests

**Mechanism:** Parse config → Evaluate rules → Explain violation → Block plan
**Fields:** config_uri, policy_id, violation, decision
**Measure:** policy compliance = passed rules / applicable rules
**Control:** Evaluate security, region, tagging and encryption policy before apply.
**Evidence:** policy-report.json maps each violation to resource and remediation.

### AI-generated test design

**Mechanism:** Provide requirements → Generate cases → Remove duplicates → Human approve
**Fields:** requirement_id, test_id, coverage, review_status
**Measure:** requirement coverage = requirements with tests / total requirements
**Control:** Seed boundary, negative, recovery and security categories; review for traceability.
**Evidence:** test-matrix.csv links every approved case to a requirement.

### Canary and blue-green validation

**Mechanism:** Deploy candidate → Route small traffic → Compare telemetry → Promote or rollback
**Fields:** candidate_digest, traffic_pct, slo_delta, decision
**Measure:** canary delta = candidate error rate - baseline error rate
**Control:** Use representative routing and minimum sample thresholds before promotion.
**Evidence:** canary-decision.json captures baseline, candidate and rollback trigger.

### Observability acceptance gate

**Mechanism:** Emit logs → Emit metrics → Propagate trace → Test alert
**Fields:** correlation_id, metric_name, trace_id, alert_route
**Measure:** telemetry coverage = instrumented critical paths / total critical paths
**Control:** Require structured logs, golden signals, trace context and tested alert routing.
**Evidence:** observability-check.json proves one correlated synthetic transaction.

### Release evidence bundle

**Mechanism:** Collect artifacts → Hash evidence → Sign decision → Retain bundle
**Fields:** release_id, artifact_hash, approver, retention_until
**Measure:** bundle completeness = present artifacts / required artifacts
**Control:** Bundle manifests, results, exceptions and approval under one release_id.
**Evidence:** release-bundle.zip inventory validates every file hash.

## Topic 3: AI-Assisted Cloud Troubleshooting, Security and Quality Management

LO3 - diagnose and resolve implementation problems with governed AI assistance and escalation

### Incident signal normalisation

**Mechanism:** Collect telemetry → Normalize fields → Deduplicate events → Create incident
**Fields:** timestamp, service, severity, fingerprint
**Measure:** noise reduction = 1 - unique incidents / raw alerts
**Control:** Normalize time, service identity and fingerprints before correlation.
**Evidence:** incident-feed.json shows one incident with linked source signals.

### Golden-signal diagnosis

**Mechanism:** Inspect latency → Inspect traffic → Inspect errors → Inspect saturation
**Fields:** p95_latency, rps, error_rate, utilisation
**Measure:** error-budget burn = error rate / allowed error rate
**Control:** Read all four golden signals and dependency telemetry together.
**Evidence:** diagnostic-scorecard.csv identifies the first violated dependency signal.

### Log clustering with AI

**Mechanism:** Parse templates → Embed messages → Cluster anomalies → Review examples
**Fields:** template_id, embedding, cluster_id, representative_log
**Measure:** cluster precision = relevant messages / sampled cluster
**Control:** Redact secrets and identifiers; validate each cluster with representative samples.
**Evidence:** log-cluster-report.json includes redaction and reviewer decisions.

### Change-event correlation

**Mechanism:** Build timeline → Join deployments → Score proximity → Test hypothesis
**Fields:** incident_time, change_id, time_delta, confidence
**Measure:** change proximity = abs(incident time - change time)
**Control:** Use correlation to prioritise hypotheses, not to assert causality.
**Evidence:** timeline.md distinguishes observation, hypothesis and confirmed cause.

### Distributed trace localisation

**Mechanism:** Follow trace → Find slow span → Inspect attributes → Confirm dependency
**Fields:** trace_id, span_id, duration_ms, status_code
**Measure:** critical-path share = span duration / trace duration
**Control:** Use the critical path and error status to localise the earliest abnormal span.
**Evidence:** trace-analysis.json names the failing span and supporting attributes.

### Network path diagnosis

**Mechanism:** Resolve DNS → Inspect route → Test policy → Capture flow
**Fields:** dns_answer, next_hop, rule_id, flow_result
**Measure:** path pass rate = successful required hops / total required hops
**Control:** Test name resolution, routing, policy and transport in order.
**Evidence:** network-diagnosis.md records evidence at each layer.

### Database incident diagnosis

**Mechanism:** Inspect waits → Inspect locks → Inspect queries → Apply safe repair
**Fields:** wait_type, lock_owner, query_hash, repair_id
**Measure:** blocked time ratio = blocked duration / transaction duration
**Control:** Capture waits, locks and plans before bounded remediation.
**Evidence:** db-diagnostic.json links the repair to the confirmed contention source.

### AI root-cause hypothesis ranking

**Mechanism:** Generate hypotheses → Attach evidence → Score confidence → Choose test
**Fields:** hypothesis_id, supporting_evidence, confidence, next_test
**Measure:** calibration gap = confidence - observed correctness
**Control:** Require falsifiable tests, counter-evidence and confidence calibration.
**Evidence:** hypothesis-register.csv preserves rejected and confirmed hypotheses.

### Runbook and remediation control

**Mechanism:** Select runbook → Check preconditions → Execute bounded action → Verify outcome
**Fields:** runbook_id, precondition, action_id, verification
**Measure:** remediation effectiveness = resolved incidents / executed actions
**Control:** Use dry-run, scope limits, reversible actions and post-action checks.
**Evidence:** remediation-ledger.json proves action, owner, result and rollback state.

### Escalation and evidence handoff

**Mechanism:** Classify severity → Apply timebox → Package evidence → Transfer owner
**Fields:** severity, timebox_min, evidence_bundle, new_owner
**Measure:** handoff completeness = required fields / escalation fields
**Control:** Escalate on severity, timebox, missing authority or unresolved dependency.
**Evidence:** escalation-ticket.md carries impact, timeline, evidence and safe next action.

### Zero-trust incident controls

**Mechanism:** Verify identity → Restrict session → Segment resource → Continuously evaluate
**Fields:** principal, device_state, segment, risk_signal
**Measure:** exposure window = revoke time - detection time
**Control:** Use short-lived credentials, continuous evaluation and rapid revocation.
**Evidence:** access-review.csv shows expiry, revocation and residual access.

### Security and quality standard mapping

**Mechanism:** Select framework → Map control → Collect evidence → Record exception
**Fields:** framework, control_id, evidence_uri, exception_expiry
**Measure:** control effectiveness = passed tests / implemented controls
**Control:** Pair each control with an owner, evidence test and expiry for exceptions.
**Evidence:** control-matrix.csv maps ISO 27001/CIS-style controls to live evidence.

### FinOps and GreenOps remediation

**Mechanism:** Detect anomaly → Explain driver → Model alternatives → Approve action
**Fields:** cost_anomaly, usage_driver, slo_impact, carbon_proxy
**Measure:** net benefit = savings - migration cost - risk cost
**Control:** Optimise only after SLO, recovery and business constraints are preserved.
**Evidence:** optimisation-plan.csv records savings, risk, owner and verification date.

### Post-incident learning loop

**Mechanism:** Build timeline → Identify control gap → Assign action → Verify prevention
**Fields:** event_id, control_gap, owner, due_date
**Measure:** recurrence rate = repeated incidents / total incidents
**Control:** Use blameless evidence, measurable actions and closure verification.
**Evidence:** post-incident-review.md links each action to a future test or alert.

## Labs

### Lab 01: Turn Requirements into a Tested Cloud Architecture

Use a bounded AI prompt and decision matrix to map user needs to service, deployment, security, recovery and cost choices.

- Folder: `labs/lab-01-requirements-to-cloud-architecture/`
- Nodes: Requirements, Constraint parser, AI proposal, Decision matrix, Human review, ADR + tests
- Acceptance: All mandatory requirements map to one component and one verification test; no unapproved assumption remains hidden.

Detailed steps:
1. Inspect requirements.csv and identify must/should/could priorities.
2. Run python3 runner.py and repair any reported missing owner or metric field.
3. Use prompt.txt with an approved AI assistant and provide only the synthetic requirements.
4. Review the scored IaaS, PaaS and SaaS alternatives in decision-matrix.csv.
5. Inspect architecture.json and trace each mandatory requirement to one component and test.
6. Run python3 verify.py and review any failed acceptance rule.
7. Record the human decision and unresolved assumptions in evidence.txt.

### Lab 02: Deploy a Local Cloud Service Integration Sandbox

Stand up a containerised web, database and cache stack that models cloud service integration without requiring credentials.

- Folder: `labs/lab-02-local-cloud-service-integration/`
- Nodes: Compose config, Web API, Database, Cache, Health probes, Integration report
- Acceptance: The web, database and cache pass health and transaction tests; the induced dependency failure is detected and recovery is proven.

Detailed steps:
1. Review docker-compose.yml and environment.example; never place a real secret in the lab.
2. Run python3 runner.py to execute the credential-free static integration checks.
3. If Docker is available, start the optional live stack with docker compose up -d --build.
4. Wait for healthy services, inspect docker compose ps and request http://localhost:8080/health.
5. Stop one dependency and observe the health and log evidence.
6. Restore the dependency and repeat the health check.
7. Record the failure and recovery evidence in evidence.txt.
8. Clean up the optional live stack with docker compose down -v, then run python3 verify.py.

### Lab 03: Validate an Infrastructure-as-Code Plan with Policy and Cost Gates

Generate a local Terraform plan, scan security and tagging rules, and compare cost-aware architecture alternatives.

- Folder: `labs/lab-03-terraform-policy-cost-plan/`
- Nodes: Terraform files, Static validation, Plan JSON, Policy gate, Cost model, Approval hash
- Acceptance: The selected plan passes policy, stays within the cost ceiling, preserves the availability requirement and carries a reviewer-bound hash.

Detailed steps:
1. Inspect main.tf and policy.json; the configuration uses terraform_data only.
2. Run terraform fmt -check and terraform validate when Terraform is installed.
3. Run python3 runner.py to produce deterministic plan.json without cloud access.
4. Inspect policy-report.json and trace each finding to policy.json.
5. Review cost-model.csv and confirm the selected option stays within the cost ceiling and availability requirement.
6. Confirm approval.json contains the current plan hash and reviewer decision.
7. Run python3 verify.py to prove policy, cost and approval evidence is complete.

### Lab 04: Run Database Migration and Integrity Tests

Apply and roll back a SQLite schema migration while proving counts, constraints, checksums and application compatibility.

- Folder: `labs/lab-04-database-migration-and-integrity-tests/`
- Nodes: Seed database, Snapshot, Forward migration, Integrity tests, Rollback, Reconcile
- Acceptance: Forward and rollback paths pass; business totals and record checksums show zero unexplained variance; the old query remains compatible.

Detailed steps:
1. Read migration.sql, rollback.sql and old_query.sql; predict backward-compatibility and data-loss risks.
2. Run python3 runner.py to create cloud_lab.db, apply the migration, execute integrity checks and rehearse rollback.
3. Inspect test-results.json for schema, row-count, business-total and rollback results.
4. Open cloud_lab.db with an approved SQLite tool and run old_query.sql if directed by the trainer.
5. Compare every observed result with the acceptance rule; do not accept application success alone.
6. Run python3 verify.py.
7. Record the baseline, observed values and any residual risk in evidence.txt.

### Lab 05: Detect a Cloud Performance Anomaly and Validate Capacity

Analyse synthetic golden-signal telemetry, detect an anomaly, find the saturation knee and propose a testable scaling rule.

- Folder: `labs/lab-05-ai-anomaly-and-load-test/`
- Nodes: Metrics CSV, Baseline window, Anomaly score, Load curve, Capacity decision, Human review
- Acceptance: The anomaly is detected, the saturation knee is identified from supplied data, and the recommendation includes one hypothesis, one test and one guardrail.

Detailed steps:
1. Inspect metrics.csv and identify the baseline and stress windows.
2. Run python3 runner.py to calculate SLO breaches and the saturation knee.
3. Open anomaly-report.json and compare CPU, latency, errors and database wait.
4. Use prompt.txt to rank hypotheses and name one falsifiable next test; do not claim causality.
5. Inspect capacity-decision.json and verify the trigger remains below the measured knee.
6. Record the human decision and guardrail in evidence.txt.
7. Run python3 verify.py.

### Lab 06: Gate a Canary Release with Observability Evidence

Compare baseline and candidate telemetry, trace one synthetic transaction and promote or roll back by an explicit SLO rule.

- Folder: `labs/lab-06-release-observability-and-canary/`
- Nodes: Release manifest, Canary traffic, Logs + traces, SLO compare, Decision, Evidence bundle
- Acceptance: The candidate is rolled back when it breaches the error and latency thresholds; digest, telemetry, trace and decision remain linked by release_id.

Detailed steps:
1. Inspect release-manifest.json and confirm the immutable artifact digest and release_id.
2. Review canary-metrics.csv and policy.json before calculating error rate and P95 comparisons.
3. Run python3 runner.py to evaluate the deterministic canary gate.
4. Inspect the slow/error span in trace.json and connect it to the candidate evidence.
5. Use prompt.txt to critique the deterministic decision, not replace it.
6. Inspect release-decision.json and evidence-bundle.json for linked identifiers.
7. Run python3 verify.py and record the named human review in evidence.txt.

### Lab 07: Triage an AIOps Incident and Execute a Bounded Remediation

Correlate synthetic alerts, logs, traces and changes, rank root-cause hypotheses and verify a reversible remediation.

- Folder: `labs/lab-07-aiops-incident-triage-and-remediation/`
- Nodes: Raw signals, Normalize + cluster, Change timeline, Hypothesis register, Runbook action, Verification
- Acceptance: The initiating change and database-pool symptom are evidenced; remediation is hash-approved, reversible and followed by recovery checks.

Detailed steps:
1. Inspect alerts.json, changes.csv and hypothesis-register.csv.
2. Run python3 runner.py to deduplicate signals, correlate the initiating change and simulate a bounded reversible remediation.
3. Open incident-report.json and separate observations from the top hypothesis.
4. Use prompt.txt to critique hypothesis-register.csv with support, counter-evidence, confidence and the next safe test.
5. Inspect remediation-ledger.json for dry-run scope, action hash, reviewer and recovery metrics.
6. Run python3 verify.py.
7. Complete escalation.txt if any recovery rule is unresolved, then record the decision in evidence.txt.

### Lab 08: Remediate Security and Cost Risk, Then Escalate the Residual Issue

Scan a cloud configuration, prioritise zero-trust and cost findings, apply safe repairs and hand off a residual issue with complete evidence.

- Folder: `labs/lab-08-security-finops-escalation-capstone/`
- Nodes: Config inventory, Security policy, Cost anomaly, Repair plan, Post-check, Escalation handoff
- Acceptance: Public access and excess role scope are removed, the cost action preserves SLO constraints, and the unresolved dependency is escalated with impact, timeline, evidence and owner.

Detailed steps:
1. Inspect cloud-config.json, policy.json, billing.csv and utilisation.csv.
2. Run python3 runner.py to generate security findings, the bounded repair plan, post-check and evidence bundle.
3. Review findings.json and map each issue to the applicable policy rule.
4. Use prompt.txt to critique repair-plan.json against exploitability, SLO, recovery and net-benefit constraints.
5. Inspect post-check.json and confirm public access, least privilege, cost and SLO results.
6. Complete escalation.txt for the unresolved cross-account identity dependency.
7. Run python3 verify.py and inspect evidence-bundle.json for files, owner and hash.

## References
- [Official course page](https://www.tertiarycourses.com.sg/ai-for-cloud-computing.html) — Course identity, duration, outcomes, funding and topic structure
- Legacy master trainer slides: reference/WSQ - Master Trainer Slides - Pearson Vue Certified IT Specialist - Cloud Computing.pptx — Registered TSC coverage and cloud-computing topic baseline
- Cloud Computing From AI: reference/Cloud Computing From AI.pdf — AIOps, FinOps, cloud-native, DevSecOps, self-healing, zero trust and sustainability mechanisms
- Advances in AI for Cloud Computing: reference/Advances in AI for Cloud.pdf — AI anomaly detection, edge-cloud resource management, security, privacy and quality-of-service mechanisms
- [NIST Cloud Computing Definition](https://csrc.nist.gov/publications/detail/sp/800-145/final) — Service/deployment models and essential characteristics
- [OpenTelemetry](https://opentelemetry.io/docs/) — Vendor-neutral logs, metrics and traces
- [FinOps Framework](https://www.finops.org/framework/) — Cloud cost allocation, optimisation and operating model
