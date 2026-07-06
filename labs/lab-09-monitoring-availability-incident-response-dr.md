# Lab 09 - Monitoring, Availability, Incident Response, and DR

## Objectives

- Plan cloud monitoring.
- Define availability and recovery targets.
- Create incident response steps.
- Design a basic disaster recovery plan.

## Steps

### Step 1 - Define monitoring signals

Complete:

| Signal | Why it matters | Alert threshold |
| --- | --- | --- |
| Website availability | Users need access | Failed health check |
| Response time | User experience | Above 3 seconds |
| Error rate | Application health | Above 2 percent |
| Database CPU | Capacity | Above 80 percent |
| Storage growth | Cost and capacity | Above forecast |
| Failed logins | Security | Spike above baseline |

### Step 2 - Plan logs

List logs to collect:

- Web access logs.
- Application error logs.
- Database audit logs.
- IAM sign-in logs.
- Firewall or network security logs.
- Backup job logs.

### Step 3 - Define availability targets

Write:

```text
Target uptime:
Recovery time objective (RTO):
Recovery point objective (RPO):
Critical users:
Critical data:
```

### Step 4 - Create incident response steps

```text
1. Detect alert.
2. Triage severity.
3. Assign owner.
4. Communicate status.
5. Mitigate issue.
6. Restore service.
7. Document root cause.
8. Update prevention actions.
```

### Step 5 - Plan disaster recovery

Complete:

| Failure | Recovery action |
| --- | --- |
| Web app instance failure | Restart or route to healthy instance |
| Database corruption | Restore from backup |
| Region outage | Fail over or restore in secondary region |
| Accidental file deletion | Restore previous object version or backup |
| Credential compromise | Disable account, rotate secrets, review logs |

### Step 6 - Plan restore testing

Write:

```text
Restore test frequency:
Test owner:
Evidence to capture:
Success criteria:
```

## Deliverable

Submit:

- Monitoring signal table.
- Log list.
- Availability targets.
- Incident response steps.
- Disaster recovery table.
- Restore test plan.

