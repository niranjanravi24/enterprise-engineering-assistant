# Orion Employee Service Portal — Secure Coding Standards

**Document ID:** ORN-SEC-001 | **Version:** 1.0 | **Status:** Mandatory engineering standard  
**Owner:** Product Security | **Classification:** Internal | **Updated:** 2026-12-01

## 1. Purpose
These standards define minimum security controls for application code, APIs, data storage, and deployment of the Orion Employee Service Portal.

## 2. Authentication and authorization
- Use the organization's approved OIDC identity provider in production.
- Validate token signature, issuer, audience, expiry, and not-before claims.
- Never treat client-side route protection as authorization.
- Enforce role and resource-ownership checks in the API.
- Apply least privilege to service accounts and database users.
- Employees may access only their own requests. Support Agent access is limited to assigned support groups.

## 3. Input validation and injection prevention
- Validate all request parameters and payloads on the server.
- Use parameterized SQL queries or a safe ORM query interface.
- Never concatenate untrusted input into SQL, shell commands, or filesystem paths.
- Allowlist category, impact, priority, status, and comment visibility values.
- Enforce upload size limits and inspect file content; do not trust filename extensions alone.

## 4. Sensitive data and secrets
- Never hardcode API keys, database passwords, signing keys, or service credentials.
- Store secrets in an approved secret manager and inject them at runtime.
- Keep local `.env` files out of version control.
- Commit `.env.example` with placeholder values only.
- Never log passwords, access tokens, session cookies, attachment contents, or secret values.
- Use TLS 1.2 or later and encryption at rest for database backups and object storage.

## 5. File upload security
- Initially allow PDF, PNG, and JPG attachments only.
- Enforce a 10 MB maximum file size.
- Store uploads in a private bucket outside the web root.
- Generate opaque storage keys; never use user-supplied filenames as storage paths.
- Scan files for malware before making them available to support agents.
- Serve downloads only after authorization checks, using short-lived signed URLs.

## 6. API security
- Apply rate limits to authentication-sensitive and search endpoints.
- Use restrictive CORS allowlists; do not use wildcard origins with credentials.
- Return generic authentication and authorization errors.
- Avoid exposing whether another employee's request exists.
- Use secure HTTP headers, including an appropriate Content-Security-Policy.
- Keep dependencies patched and remove unused packages.

## 7. Audit and monitoring
- Record changes to request status, priority, assignment, and comment visibility.
- Audit events include actor, event type, timestamp, and relevant before/after values.
- Restrict audit-log access to authorized operational roles.
- Alert on repeated authorization failures, unusual request volume, and repeated file-scan failures.
- Include correlation IDs in logs, but exclude secrets and sensitive content.

## 8. Secure development lifecycle
- Require peer review for authentication, authorization, file handling, and data-access changes.
- Run automated tests for access-control boundaries.
- Run static analysis and dependency vulnerability checks in CI.
- Fix critical and high-severity vulnerabilities before production unless a documented risk exception is approved.
- Exceptions identify an owner, rationale, compensating control, and expiry date.

## 9. Security acceptance checklist
1. An employee cannot read another employee's request.
2. An employee cannot read an internal comment.
3. An employee cannot change their role by modifying a request payload.
4. Invalid or expired tokens are rejected.
5. SQL injection payloads are handled as data, not executable SQL.
6. Disallowed file types and files larger than 10 MB are rejected.
7. Secrets do not appear in source control or application logs.
8. Audit events are created for privileged workflow changes.
