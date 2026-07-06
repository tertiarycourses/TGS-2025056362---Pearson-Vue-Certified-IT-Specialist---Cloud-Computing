# Lab 03 - Cloud Account, Region, Resource, and Tag Planning

## Objectives

- Plan a safe cloud account structure.
- Choose a region.
- Define naming and tagging standards.
- Create a resource inventory.

## Steps

### Step 1 - Plan account safety

Create this checklist:

```text
[ ] Root or owner account protected with MFA
[ ] Daily admin work uses named user accounts
[ ] Billing alerts enabled
[ ] No shared admin passwords
[ ] Access keys avoided unless required
[ ] Lab resources deleted after use
```

### Step 2 - Select a region

Choose a primary region based on:

- User location.
- Service availability.
- Data residency needs.
- Latency.
- Cost.
- Disaster recovery options.

Write:

```text
Primary region:
Reason:
Secondary or backup region:
Reason:
```

### Step 3 - Create naming standards

Use this pattern:

```text
<project>-<environment>-<service>-<number>
```

Examples:

```text
contoso-prod-web-01
contoso-prod-db-01
contoso-dev-storage-01
```

### Step 4 - Create tags

Complete:

| Tag | Example | Purpose |
| --- | --- | --- |
| Project | contoso-cloud | Group resources |
| Environment | dev, test, prod | Separate lifecycle |
| Owner | training-ops | Accountability |
| CostCenter | courses | Cost reporting |
| DataClass | public, internal, confidential | Security handling |

### Step 5 - Create a target inventory

| Resource | Name | Region | Tags |
| --- | --- | --- | --- |
| Web app | contoso-prod-web-01 | | |
| Managed database | contoso-prod-db-01 | | |
| Object storage | contoso-prod-storage-01 | | |
| Load balancer | contoso-prod-lb-01 | | |
| Monitoring workspace | contoso-prod-monitor-01 | | |

## Deliverable

Submit:

- Account safety checklist.
- Region decision.
- Naming standard.
- Tagging table.
- Target inventory.

