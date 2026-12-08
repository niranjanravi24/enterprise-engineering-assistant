# Orion Employee Service Portal — Product Requirements

**Document ID:** ORN-PRD-001 | **Version:** 1.0 | **Status:** Approved for prototype  
**Owner:** Enterprise Applications Team | **Classification:** Internal | **Updated:** 2026-12-01

## 1. Purpose
The Orion Employee Service Portal gives employees one place to request internal services, track request progress, and find answers to common workplace questions. The first release focuses on IT support requests and access requests.

## 2. Business goals
- Reduce duplicate support tickets by making request status and knowledge articles easy to find.
- Capture complete information when an employee submits a request.
- Give support agents a consistent queue with clear ownership and priority.
- Maintain an auditable history of request creation and status changes.

## 3. User roles
| Role | Responsibilities |
|---|---|
| Employee | Create requests, view their own requests, add comments, search help articles |
| Support Agent | View assigned requests, update status, add internal notes, request more information |
| Service Manager | View team queues and reports, reassign requests |
| Administrator | Manage users, roles, categories and service configuration |

Employees must not view requests submitted by other employees. Support Agents may view requests assigned to their support group. Service Managers may view requests for groups they manage.

## 4. Functional requirements
### FR-01: Authentication
Users sign in using the organization's identity provider. A prototype may use a local development identity adapter, but production authentication must use the approved identity provider.

### FR-02: Create a request
An authenticated employee can submit a request with:
- Short title (required, maximum 120 characters)
- Detailed description (required, maximum 5,000 characters)
- Category (required): Hardware, Software, Access, Network, or Other
- Impact: Individual, Team, or Department
- Optional attachment: PDF, PNG, JPG; maximum 10 MB

The system assigns a unique request number and records the creator and creation timestamp.

### FR-03: Track a request
Employees can view the status and timeline of their own requests. Supported statuses: `Submitted`, `Triaged`, `In Progress`, `Waiting for Employee`, `Resolved`, and `Closed`.

### FR-04: Triage and assignment
A Support Agent can set priority to `Low`, `Normal`, `High`, or `Critical`, assign a support group, and add an internal note. Internal notes must never be visible to employees.

### FR-05: Comments
Employees and agents can add comments. Each comment records author, timestamp, and visibility (`public` or `internal`). Employees can only see public comments.

### FR-06: Knowledge search
Employees can search approved knowledge articles using keywords or natural-language questions. Results show article title, summary, and last-reviewed date.

### FR-07: Notifications
Send email when a request is created, assigned, moved to `Waiting for Employee`, or resolved. Delivery failures must be logged and retried.

### FR-08: Audit history
Record who changed request status, priority, assignment, or visibility and when.

## 5. Non-functional requirements
- Production availability target: 99.5% monthly.
- Typical request-list response time: under 2 seconds at 100 concurrent users.
- Initial knowledge-search response time: under 3 seconds.
- All network traffic uses TLS 1.2 or later.
- Store timestamps in UTC and display them in the user's locale.
- Support the latest two stable versions of Chrome, Edge, and Firefox.
- Check uploaded files before making them available to support agents.

## 6. Acceptance criteria
1. An employee can create a request and receives a unique request number.
2. An employee cannot retrieve another employee's request by changing the request ID in the URL.
3. An agent can assign a request and move it through supported statuses.
4. Internal notes are excluded from employee-facing API responses.
5. A status change creates an audit event with actor, old value, new value, and timestamp.
6. Knowledge search returns only articles marked `Approved`.

## 7. Out of scope for the first release
- Mobile-native applications
- Automated approval of privileged access
- Direct integration with payroll or HR systems
- AI-generated actions that change request status without human confirmation
