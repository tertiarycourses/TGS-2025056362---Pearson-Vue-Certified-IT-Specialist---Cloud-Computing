# Lab 07 - Identity, Access Management, and Security Controls

## Objectives

- Apply least privilege.
- Plan IAM roles and groups.
- Identify key security controls.
- Build a basic cloud security checklist.

## Steps

### Step 1 - Define IAM roles

Complete:

| Role | Required access |
| --- | --- |
| Cloud administrator | Manage cloud account and policies |
| Developer | Deploy application to dev/test |
| Database administrator | Manage database configuration and backups |
| Support operator | View application status and support dashboards |
| Auditor | Read-only access to logs and configuration |

### Step 2 - Apply least privilege

For each user type, remove unnecessary access:

| User type | Should not have |
| --- | --- |
| Developer | Billing owner access |
| Support operator | Database write access |
| Auditor | Ability to delete resources |
| Application service account | Console login |

### Step 3 - Plan MFA and access reviews

Create:

```text
[ ] MFA required for administrators
[ ] MFA required for billing users
[ ] Quarterly access review
[ ] Remove inactive users
[ ] Separate human users and service accounts
[ ] No shared admin accounts
```

### Step 4 - Plan encryption and secrets

Complete:

| Data or secret | Control |
| --- | --- |
| Database data | Encryption at rest |
| Browser traffic | TLS/HTTPS |
| Application connection string | Secret manager |
| Backup files | Encrypted backup storage |
| Admin password | MFA and password policy |

### Step 5 - Create a security baseline

Include:

- IAM least privilege.
- MFA.
- Network restrictions.
- Private database.
- Encryption at rest and in transit.
- Logging enabled.
- Backup enabled.
- Vulnerability and patch process.

## Deliverable

Submit:

- IAM role table.
- Least privilege table.
- MFA and access review checklist.
- Encryption and secrets table.
- Security baseline checklist.

