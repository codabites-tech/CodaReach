# PROJECT_SPECIFICATION.md

# CodaReach - Master Project Specification (Single Source of Truth)

Version: 1.0
Status: LOCKED FOUNDATION

## Purpose
CodaReach is a production-ready cold outreach platform built from scratch.
This document is the permanent architectural reference for the project.
Any AI or developer working on the project MUST read this document first.

## Core Principles
- Never change architecture without approval.
- Keep business logic in services.
- API routes remain thin.
- Queue-based sending only.
- Contacts are permanent records.
- Campaigns operate on contacts.
- Every email send becomes a queue job.
- Everything is logged.
- Production-ready code only.

## Tech Stack

Backend:
- Python
- FastAPI
- SQLAlchemy
- Alembic
- APScheduler
- Jinja2
- Pydantic

Frontend:
- React
- Vite
- Tailwind CSS
- shadcn/ui

Database:
- SQLite (development)
- PostgreSQL (production)

Email Provider:
- Resend (primary)
- Provider abstraction for future support

Authentication:
- JWT
- bcrypt

## Folder Structure

```
CodaReach/
│
├── README.md
├── PROJECT_SPECIFICATION.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── .gitignore
├── .env.example
├── docker-compose.yml
├── Dockerfile
│
├── backend/
│   ├── requirements.txt
│   ├── alembic.ini
│   ├── .env
│   │
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── lifespan.py
│   │   │
│   │   ├── api/
│   │   │   ├── router.py
│   │   │   │
│   │   │   └── v1/
│   │   │       ├── auth.py
│   │   │       ├── users.py
│   │   │       ├── contacts.py
│   │   │       ├── contact_lists.py
│   │   │       ├── campaigns.py
│   │   │       ├── templates.py
│   │   │       ├── sender_accounts.py
│   │   │       ├── queue.py
│   │   │       ├── analytics.py
│   │   │       ├── email_logs.py
│   │   │       ├── replies.py
│   │   │       ├── settings.py
│   │   │       ├── dashboard.py
│   │   │       ├── uploads.py
│   │   │       ├── webhooks.py
│   │   │       └── health.py
│   │   │
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── database.py
│   │   │   ├── logger.py
│   │   │   ├── scheduler.py
│   │   │   ├── startup.py
│   │   │   └── shutdown.py
│   │   │
│   │   ├── database/
│   │   │   ├── base.py
│   │   │   ├── session.py
│   │   │   ├── seed.py
│   │   │   └── migrations/
│   │   │
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── contact.py
│   │   │   ├── contact_list.py
│   │   │   ├── campaign.py
│   │   │   ├── campaign_contact.py
│   │   │   ├── template.py
│   │   │   ├── sender_account.py
│   │   │   ├── queue.py
│   │   │   ├── email_log.py
│   │   │   ├── reply.py
│   │   │   ├── webhook.py
│   │   │   ├── setting.py
│   │   │   └── activity.py
│   │   │
│   │   ├── repositories/
│   │   │   ├── user_repository.py
│   │   │   ├── contact_repository.py
│   │   │   ├── campaign_repository.py
│   │   │   ├── template_repository.py
│   │   │   ├── queue_repository.py
│   │   │   ├── sender_repository.py
│   │   │   └── analytics_repository.py
│   │   │
│   │   ├── services/
│   │   │   ├── auth_service.py
│   │   │   ├── user_service.py
│   │   │   ├── contact_service.py
│   │   │   ├── contact_list_service.py
│   │   │   ├── campaign_service.py
│   │   │   ├── template_service.py
│   │   │   ├── queue_service.py
│   │   │   ├── sender_service.py
│   │   │   ├── resend_service.py
│   │   │   ├── analytics_service.py
│   │   │   ├── reply_tracker_service.py
│   │   │   ├── scheduler_service.py
│   │   │   ├── webhook_service.py
│   │   │   ├── import_service.py
│   │   │   ├── export_service.py
│   │   │   ├── validation_service.py
│   │   │   └── notification_service.py
│   │   │
│   │   ├── workers/
│   │   │   ├── send_worker.py
│   │   │   ├── retry_worker.py
│   │   │   ├── reply_worker.py
│   │   │   ├── scheduler_worker.py
│   │   │   └── cleanup_worker.py
│   │   │
│   │   ├── middleware/
│   │   │   ├── auth.py
│   │   │   ├── cors.py
│   │   │   ├── logging.py
│   │   │   ├── rate_limit.py
│   │   │   └── exception_handler.py
│   │   │
│   │   ├── security/
│   │   │   ├── jwt.py
│   │   │   ├── password.py
│   │   │   ├── encryption.py
│   │   │   └── permissions.py
│   │   │
│   │   ├── schemas/
│   │   │   ├── auth.py
│   │   │   ├── user.py
│   │   │   ├── contact.py
│   │   │   ├── campaign.py
│   │   │   ├── template.py
│   │   │   ├── queue.py
│   │   │   ├── analytics.py
│   │   │   ├── sender.py
│   │   │   └── settings.py
│   │   │
│   │   ├── templates/
│   │   │   ├── cold_email.html
│   │   │   ├── follow_up.html
│   │   │   ├── plain.txt
│   │   │   └── layouts/
│   │   │
│   │   ├── utils/
│   │   │   ├── csv_importer.py
│   │   │   ├── excel_importer.py
│   │   │   ├── validators.py
│   │   │   ├── formatter.py
│   │   │   ├── helpers.py
│   │   │   ├── email_builder.py
│   │   │   ├── delay_generator.py
│   │   │   └── file_manager.py
│   │   │
│   │   ├── events/
│   │   │   ├── email_sent.py
│   │   │   ├── email_failed.py
│   │   │   └── reply_received.py
│   │   │
│   │   ├── jobs/
│   │   │   ├── send_email_job.py
│   │   │   ├── retry_job.py
│   │   │   ├── reply_check_job.py
│   │   │   └── cleanup_job.py
│   │   │
│   │   ├── constants/
│   │   │   ├── status.py
│   │   │   ├── roles.py
│   │   │   ├── providers.py
│   │   │   └── settings.py
│   │   │
│   │   ├── exceptions/
│   │   │   ├── api_exceptions.py
│   │   │   ├── database_exceptions.py
│   │   │   └── email_exceptions.py
│   │   │
│   │   └── dependencies/
│   │       ├── auth.py
│   │       ├── database.py
│   │       └── permissions.py
│   │
│   ├── uploads/
│   │   ├── csv/
│   │   ├── excel/
│   │   └── attachments/
│   │
│   ├── logs/
│   │   ├── app.log
│   │   ├── worker.log
│   │   └── error.log
│   │
│   └── tests/
│       ├── unit/
│       ├── integration/
│       └── e2e/
│
├── frontend/
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── index.html
│   │
│   ├── public/
│   │   ├── favicon.ico
│   │   └── logo.png
│   │
│   └── src/
│       ├── main.jsx
│       ├── App.jsx
│       │
│       ├── assets/
│       ├── styles/
│       ├── layouts/
│       ├── hooks/
│       ├── context/
│       ├── routes/
│       ├── services/
│       ├── utils/
│       ├── constants/
│       │
│       ├── pages/
│       │   ├── Login/
│       │   ├── Dashboard/
│       │   ├── Contacts/
│       │   ├── ContactLists/
│       │   ├── Campaigns/
│       │   ├── Templates/
│       │   ├── Analytics/
│       │   ├── Queue/
│       │   ├── Settings/
│       │   └── Profile/
│       │
│       ├── components/
│       │   ├── common/
│       │   ├── dashboard/
│       │   ├── contacts/
│       │   ├── campaigns/
│       │   ├── templates/
│       │   ├── analytics/
│       │   ├── queue/
│       │   ├── settings/
│       │   └── ui/
│       │
│       └── types/
│
├── docs/
│   ├── architecture.md
│   ├── api.md
│   ├── database.md
│   ├── deployment.md
│   ├── workflows.md
│   └── ui-guidelines.md
│
├── infrastructure/
│   ├── nginx/
│   ├── docker/
│   ├── scripts/
│   └── monitoring/
│
└── .github/
    └── workflows/
        ├── backend.yml
        └── frontend.yml
```

## Database

### users
id, full_name, email, password_hash, created_at

### contacts
id, first_name, last_name, email(unique), company, website,
phone, linkedin, country, city, notes, tags, created_at

Global status is NOT stored here.

### campaigns
id, name, subject, template_id, sender_account_id,
delay_seconds, daily_limit, status, created_at

### templates
id, name, subject, html_body, text_body, created_at

### campaign_contacts
id
campaign_id
contact_id
status
created_at

Status:
Pending
Queued
Sending
Sent
Failed
Replied
Bounced
Unsubscribed

### queue
id
campaign_contact_id
scheduled_at
attempts
status
error
sent_at

### email_logs
id
campaign_contact_id
provider
provider_message_id
status
response
created_at

### sender_accounts
id
provider
email
api_key
daily_limit
enabled

### settings
id
default_sender
timezone
retry_count

## Workflow

Contacts
↓
Campaign
↓
CampaignContacts
↓
Queue
↓
Worker
↓
Resend
↓
Email Logs
↓
Analytics

## Services

contact_service
campaign_service
template_service
queue_service
sender_service
analytics_service
reply_tracker_service
scheduler_service

Each service has ONE responsibility.

## Workers

send_worker
retry_worker
reply_worker

Workers never contain business rules.
They execute jobs only.

## Queue Rules

- Never send directly.
- Always create queue jobs.
- Queue survives restarts.
- Failed jobs retry.
- Pause/Resume supported.

## Contacts Module

Features:
- Manual add
- CSV import
- Excel import
- Paste emails
- Search
- Filter
- Tags
- Edit
- Delete

## Campaign Module

- Create
- Pause
- Resume
- Clone
- Delete
- Schedule
- Daily limit
- Delay

## Templates

Supports variables:

{{name}}
{{company}}
{{website}}
{{email}}

HTML + Plain text.

## Sending Engine

Queue -> Worker -> Provider

Worker:
1. Pick next pending job
2. Build template
3. Call provider
4. Save provider message id
5. Update status
6. Log result
7. Wait configured delay
8. Continue

## Reply Tracking

Monitor mailbox.
Match reply to provider message/thread.
Update campaign_contact status to Replied.

## Dashboard

Cards:
- Contacts
- Campaigns
- Queue
- Sent
- Failed
- Replies
- Pending

## API Style

/api/auth
/api/contacts
/api/campaigns
/api/templates
/api/settings
/api/analytics

RESTful endpoints only.

## Coding Rules

- Type hints everywhere.
- Modular code.
- No duplicated logic.
- Environment variables for secrets.
- Logging for important actions.
- Unit-test services.
- Keep functions small.

## Future Features

- AI personalization
- A/B testing
- Link tracking
- Webhooks
- Multi-provider
- Teams
- SaaS billing
- White-label

## AI Instructions

Before changing code:
1. Read this file.
2. Preserve architecture.
3. Do not rename folders unless approved.
4. Do not move business logic into routes.
5. Reuse existing services.
6. Document new modules.
7. Keep backward compatibility.
8. Ask before major schema changes.

END OF SPECIFICATION
