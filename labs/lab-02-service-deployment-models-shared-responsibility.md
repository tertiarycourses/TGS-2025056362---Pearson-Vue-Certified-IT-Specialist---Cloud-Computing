# Lab 02 - Service Models, Deployment Models, and Shared Responsibility

## Objectives

- Compare IaaS, PaaS, and SaaS.
- Compare public, private, hybrid, and multi-cloud.
- Explain shared responsibility.

## Steps

### Step 1 - Classify service models

Complete:

| Requirement | Best fit | Reason |
| --- | --- | --- |
| Lift and shift an existing server | IaaS | Closest to current VM/server model |
| Host a web app without managing OS patches | PaaS | Provider manages more platform tasks |
| Use hosted email or CRM | SaaS | Complete application delivered by vendor |
| Run event-driven tasks | Serverless | Executes code without managing servers |

### Step 2 - Compare deployment models

| Model | Description | Example use |
| --- | --- | --- |
| Public cloud | Provider-owned infrastructure shared across customers | Web app hosting |
| Private cloud | Cloud-like environment dedicated to one organization | Strict internal workloads |
| Hybrid cloud | Mix of on-premises and cloud | Gradual migration |
| Multi-cloud | Use of more than one public cloud provider | Vendor diversity |

### Step 3 - Build a shared responsibility table

Complete:

| Area | Customer responsibility | Provider responsibility |
| --- | --- | --- |
| Physical data center | No | Yes |
| Guest operating system on VM | Yes | No |
| Managed database patching | Limited | Yes |
| User access permissions | Yes | No |
| Data classification | Yes | No |
| Cloud platform availability | Limited | Yes |

### Step 4 - Apply to Contoso

Choose a model:

```text
Website: PaaS web app
Database: Managed relational database
File uploads: Object storage
Admin identity: Cloud IAM with MFA
```

Write why this reduces operational work compared with self-managed servers.

### Step 5 - Identify responsibility mistakes

For each mistake, write the correction:

1. "The provider secures all our data."
2. "Managed database means no backup plan is needed."
3. "Cloud storage is private by default forever."
4. "MFA is optional for admin users."

## Deliverable

Submit:

- Service model table.
- Deployment model table.
- Shared responsibility table.
- Contoso service model recommendation.
- Responsibility mistake corrections.

