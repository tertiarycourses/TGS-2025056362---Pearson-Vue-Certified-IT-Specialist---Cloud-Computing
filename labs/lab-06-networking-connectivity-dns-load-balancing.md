# Lab 06 - Networking, Connectivity, DNS, and Load Balancing

## Objectives

- Explain basic cloud networking components.
- Design a simple network for a web application.
- Identify public and private resources.
- Plan DNS, routing, and load balancing.

## Steps

### Step 1 - Define network terms

Define:

- Virtual network or VPC.
- Subnet.
- Route table.
- Security group or network security rule.
- Public IP.
- Private IP.
- DNS.
- Load balancer.

### Step 2 - Classify resources

| Resource | Public or private | Reason |
| --- | --- | --- |
| Public website endpoint | Public | Users need browser access |
| Web app instances | Private if behind load balancer | Reduce direct exposure |
| Database | Private | Should not be internet-facing |
| Admin access | Restricted | Only approved admins |
| Object storage | Mixed | Public brochures, private uploads |

### Step 3 - Draw a network diagram

Include:

```text
Internet
-> DNS
-> Load balancer or application gateway
-> Web app subnet
-> Database private subnet
-> Monitoring/logging
```

### Step 4 - Define traffic rules

Complete:

| Source | Destination | Port or protocol | Allow? |
| --- | --- | --- | --- |
| Internet | Website endpoint | HTTPS 443 | Yes |
| Internet | Database | Database port | No |
| Web app | Database | Database port | Yes |
| Admin user | Admin portal | HTTPS 443 | Yes, with MFA |
| Unknown source | Management port | SSH/RDP | No |

### Step 5 - Plan DNS

Write:

```text
Production domain:
DNS target:
TLS certificate required:
Health check path:
```

### Step 6 - Add availability checks

Answer:

1. What happens if one web instance fails?
2. How should the load balancer detect unhealthy instances?
3. What should be logged for network troubleshooting?

## Deliverable

Submit:

- Network term definitions.
- Resource classification table.
- Network diagram.
- Traffic rules.
- DNS plan.
- Availability answers.

