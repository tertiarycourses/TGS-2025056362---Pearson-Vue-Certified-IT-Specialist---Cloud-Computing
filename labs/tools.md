# Lab Tools and Setup

## Required Tools

- Web browser
- diagrams.net or another diagramming tool
- Spreadsheet tool
- Text editor
- Optional cloud free-tier account or instructor sandbox

## Learner Folder

Create:

```text
pearson-cloud-labs/
|-- diagrams/
|-- worksheets/
|-- screenshots/
`-- notes/
```

## Cost Safety

If you use a live cloud account:

1. Enable multi-factor authentication.
2. Create a budget alert if the provider supports it.
3. Use free-tier resources only.
4. Delete all lab resources after class.
5. Never paste access keys or passwords into shared documents.

## Starter Inventory

Use this inventory for the labs:

| Component | Current state | Notes |
| --- | --- | --- |
| Public website | One web server | Needs public access |
| Application server | One app server | Handles registration workflow |
| Database | One relational database | Stores users and registrations |
| File storage | Local upload folder | Stores brochures and images |
| Admin access | Local admin accounts | Needs stronger access control |
| Backups | Manual daily copy | Needs scheduled backup and restore test |
| Monitoring | Basic server checks | Needs logs, metrics, and alerts |

## Architecture Diagram Rules

Every diagram should include:

- Users or clients.
- Network boundary.
- Compute service.
- Database or storage.
- Identity boundary.
- Monitoring or logging component.
- Backup or recovery component where relevant.

