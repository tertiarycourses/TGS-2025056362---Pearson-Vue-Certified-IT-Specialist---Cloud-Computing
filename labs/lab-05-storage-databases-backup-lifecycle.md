# Lab 05 - Cloud Storage, Databases, Backup, and Lifecycle

## Objectives

- Compare object, block, file, archive, and database storage.
- Choose storage for application needs.
- Design backup and lifecycle rules.

## Steps

### Step 1 - Match storage types

| Need | Storage type | Reason |
| --- | --- | --- |
| Course images and brochures | Object storage | Durable and web-friendly |
| VM operating system disk | Block storage | Attached disk for compute |
| Shared folder for multiple servers | File storage | File protocol access |
| Registration records | Managed relational database | Structured transactional data |
| Old logs | Archive storage | Low-cost long-term retention |

### Step 2 - Plan database migration

Complete:

| Item | Decision |
| --- | --- |
| Database type | Managed relational database |
| Backup frequency | Daily automated backup |
| Retention | 30 days |
| Encryption | Enabled at rest and in transit |
| Restore test | Monthly |

### Step 3 - Plan object storage

Write rules:

```text
Course brochures are public only if approved.
Uploaded admin files are private.
Object versioning is enabled for important documents.
Access logs are enabled.
```

### Step 4 - Create lifecycle rules

| Data | Rule |
| --- | --- |
| Temporary exports | Delete after 7 days |
| Access logs | Move to archive after 90 days |
| Old brochures | Review annually |
| Backups | Retain for 30 days unless compliance requires longer |

### Step 5 - Identify storage risks

List mitigations for:

- Public bucket or container misconfiguration.
- No restore test.
- No encryption.
- Excessive retention.
- Accidental deletion.

## Deliverable

Submit:

- Storage matching table.
- Database migration plan.
- Object storage rules.
- Lifecycle rules.
- Storage risk mitigations.

