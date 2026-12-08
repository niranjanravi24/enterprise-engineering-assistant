# Orion Employee Service Portal — API Reference

**Document ID:** ORN-API-001 | **Version:** 1.0 | **Status:** Draft  
**Owner:** API Engineering Team | **Classification:** Internal | **Updated:** 2026-12-01

## 1. Conventions
Base path: `/api/v1`. All endpoints require an OIDC bearer access token unless explicitly marked otherwise. Bodies use JSON. Timestamps use ISO 8601 UTC. Responses include `X-Correlation-ID`.

## 2. Common error response
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "The request payload is invalid.",
    "details": [{"field": "title", "issue": "Title is required."}],
    "correlationId": "corr-example-001"
  }
}
```

## 3. Endpoints
### POST /requests
Creates a service request.

Example:
```json
{
  "title": "VPN access is unavailable",
  "description": "The VPN client reports that the connection profile cannot be loaded.",
  "category": "Network",
  "impact": "Individual"
}
```
Returns `201 Created`. Response includes `id`, `requestNumber`, `status`, `priority`, `createdAt`, and `createdBy`. Initial status is `Submitted`; initial priority is `Normal`.

### GET /requests
Lists requests visible to the authenticated user. Optional query parameters: `status`, `priority`, `page` (default 1), `pageSize` (default 20, maximum 100). Employees receive only their own requests. Support Agents receive requests assigned to their support group. Service Managers receive requests for groups they manage.

### GET /requests/{requestId}
Returns a request if the caller is authorized. Returns `404` when the request does not exist or is not visible to the caller, to avoid disclosing its existence.

### PATCH /requests/{requestId}/status
Updates status. Requires Support Agent or Service Manager role.

Example:
```json
{"status": "In Progress", "reason": "Assigned to the network support queue."}
```
The API validates the transition and writes an audit event.

### POST /requests/{requestId}/comments
Adds a comment.

Example:
```json
{"body": "Please confirm whether the issue occurs on the office network.", "visibility": "public"}
```
Only Support Agents and Service Managers may create `internal` comments. Employee responses must never include internal comments.

### GET /knowledge/search
Searches approved knowledge articles. Parameters: `q` (required, maximum 500 characters) and `limit` (default 5, maximum 20).

Example response:
```json
{
  "results": [{
    "articleId": "KB-NET-014",
    "title": "Troubleshooting VPN Profile Errors",
    "summary": "Steps to refresh a damaged VPN profile.",
    "lastReviewed": "2026-11-15"
  }]
}
```

## 4. HTTP status codes
| Code | Meaning |
|---|---|
| 200 | Request succeeded |
| 201 | Resource created |
| 400 | Invalid syntax or unsupported value |
| 401 | Missing or invalid authentication |
| 403 | Caller lacks permission |
| 404 | Resource not found or not visible |
| 409 | Conflicting state transition |
| 422 | Payload validation failed |
| 429 | Rate limit exceeded |
| 500 | Unexpected server error |

## 5. Validation rules
- `title`: 1–120 characters after trimming.
- `description`: 1–5,000 characters.
- `category`: `Hardware`, `Software`, `Access`, `Network`, or `Other`.
- `impact`: `Individual`, `Team`, or `Department`.
- `pageSize`: 1–100.
- Knowledge-search `limit`: 1–20.

## 6. Security requirements
Validate token signature, issuer, audience, and expiry. Enforce authorization server-side for every request. Filter internal comments before employee-facing responses. Paginate list endpoints. Never return stack traces or database details.
