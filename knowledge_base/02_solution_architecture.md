# Orion Employee Service Portal — Solution Architecture

**Document ID:** ORN-ARCH-001 | **Version:** 1.0 | **Status:** Reference architecture  
**Owner:** Solution Architecture Group | **Classification:** Internal | **Updated:** 2026-12-01

## 1. Architecture overview
The portal uses a three-tier web architecture. The browser hosts a React single-page application. A Node.js and Express API provides business operations. PostgreSQL stores transactional data. Private object storage holds uploaded attachments. A background worker handles notifications and file-scanning jobs.

## 2. Logical components
| Component | Technology | Responsibility |
|---|---|---|
| Web client | React + TypeScript | UI, client-side validation, API calls |
| API service | Node.js + Express | Authentication middleware, authorization, request workflows |
| Relational database | PostgreSQL 15+ | Users, requests, comments, assignments, audit events |
| Object storage | S3-compatible storage | Uploaded request attachments |
| Background worker | Node.js worker process | Email delivery, retries, attachment scanning |
| Identity provider | OIDC-compatible provider | Authentication and identity claims |
| Email provider | SMTP/API integration | Request and status notifications |

## 3. Deployment topology
- Serve the React application through a static web host or CDN.
- Run the Express API in a container behind an HTTPS load balancer.
- Run the background worker as a separate container using the same application image.
- Use a managed PostgreSQL service with automated backups.
- Store attachments in a private object-storage bucket.
- Inject secrets at runtime through the deployment platform's secret manager.
- Keep the API and worker in private network segments. Only the HTTPS load balancer is publicly reachable. Restrict database access to API and worker security groups.

## 4. Data model
### users
`id` UUID primary key; `identity_subject` VARCHAR(255) unique and not null; `display_name` VARCHAR(150) not null; `email` VARCHAR(254) unique and not null; `role` VARCHAR(30) not null; `created_at` TIMESTAMPTZ not null.

### service_requests
`id` UUID primary key; `request_number` VARCHAR(20) unique and not null; `created_by` UUID foreign key to users; `assigned_group` VARCHAR(80) nullable; `title` VARCHAR(120) not null; `description` TEXT not null; `category` VARCHAR(30) not null; `impact` VARCHAR(20) not null; `priority` VARCHAR(20) not null; `status` VARCHAR(30) not null; `created_at` and `updated_at` TIMESTAMPTZ not null.

### comments
`id` UUID primary key; `request_id` UUID foreign key to service_requests; `author_id` UUID foreign key to users; `body` TEXT not null; `visibility` VARCHAR(10) not null; `created_at` TIMESTAMPTZ not null.

### audit_events
`id` UUID primary key; `request_id` UUID foreign key to service_requests; `actor_id` UUID foreign key to users; `event_type` VARCHAR(40) not null; `old_value` and `new_value` JSONB nullable; `created_at` TIMESTAMPTZ not null.

## 5. Key data flows
### Request creation
1. Employee submits a request through the React client.
2. API validates the access token and payload.
3. API checks category and impact values.
4. API creates the request and audit event in one database transaction.
5. API publishes a notification job.
6. Worker sends the confirmation email and records delivery outcome.

### Knowledge search
1. Client sends a search phrase to the API.
2. API searches only approved knowledge articles.
3. API returns ranked article metadata and links.
4. Client displays results and article review date.

## 6. Reliability and operations
- Perform daily PostgreSQL backups and enable point-in-time recovery where supported.
- Expose `/health/live` and `/health/ready`.
- Retry transient email failures up to three times with exponential backoff.
- Move failed jobs to a dead-letter queue for operator review.
- Include correlation ID, timestamp, component, severity, and event name in logs.
- Never log passwords, access tokens, attachment contents, or secrets.

## 7. Architecture decisions
- **ADR-001 — PostgreSQL:** selected for relational integrity, transactions, and flexible audit-event storage.
- **ADR-002 — Separate worker:** email delivery and file scanning must not block API request handling.
- **ADR-003 — Private attachment storage:** use private buckets and short-lived signed URLs after authorization checks.

## 8. Open decisions
Final hosting provider and region; identity provider configuration; email provider and sender domain; attachment malware-scanning product.
