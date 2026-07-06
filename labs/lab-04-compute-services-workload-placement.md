# Lab 04 - Compute Services and Workload Placement

## Objectives

- Compare virtual machines, containers, PaaS, and serverless.
- Match workloads to compute options.
- Plan scaling and availability for a simple application.

## Steps

### Step 1 - Compare compute options

Complete:

| Option | Best for | Operations effort |
| --- | --- | --- |
| Virtual machine | Lift-and-shift server workload | High |
| Container | Portable packaged application | Medium |
| PaaS web app | Managed web application hosting | Low |
| Serverless function | Short event-driven tasks | Low |

### Step 2 - Classify Contoso workloads

| Workload | Recommended compute | Reason |
| --- | --- | --- |
| Public registration website | PaaS web app | Less OS management |
| Background email job | Serverless function | Runs only when triggered |
| Legacy admin script | Virtual machine | May require full OS control |
| Image resizing task | Serverless function | Event-driven after upload |

### Step 3 - Define scaling rules

Write simple rules:

```text
Scale out web app when CPU is above 70 percent for 10 minutes.
Scale in when CPU is below 30 percent for 30 minutes.
Send alert if error rate is above 2 percent.
```

### Step 4 - Plan availability

Answer:

1. Should the website run on one instance or multiple instances?
2. What happens if one instance fails?
3. What service should distribute traffic?
4. What monitoring signal should trigger an alert?

### Step 5 - Draw a compute diagram

Include:

- Users.
- Load balancer or application entry point.
- Web application compute.
- Background function.
- Database connection.
- Monitoring.

## Deliverable

Submit:

- Compute comparison table.
- Workload placement table.
- Scaling rules.
- Availability answers.
- Compute diagram.

