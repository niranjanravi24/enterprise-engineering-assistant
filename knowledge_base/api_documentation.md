# API Design and Documentation Guidelines

## 1. RESTful Resource Naming

* Use plural nouns for resource collections (`/users`, `/orders`) and resource identifiers for single items (`/users/{user_id}`); avoid verbs in endpoint paths.

* Use lowercase kebab-case for multi-word URL segments (`/payment-methods`, `/order-items`).

* Express hierarchical relationships cleanly up to two levels deep (`/users/{user_id}/orders`), using query parameters for deeper filtering.

* Map standard CRUD actions to HTTP methods: `GET` (read), `POST` (create), `PUT` (full replace), `PATCH` (partial update), and `DELETE` (remove).

## 2. API Versioning and Lifecycle

* Include a major version prefix in the URL path (`/api/v1/users`) to allow breaking changes without disrupting existing consumers.

* Maintain backward compatibility within the same major version by only adding optional request fields or new response properties.

* Communicate deprecations early using `Deprecation` and `Sunset` HTTP headers alongside clear migration guides in the documentation.

## 3. Request Parameters and Payloads

* Use path parameters for required resource identification (`/items/{item_id}`), query parameters for optional filtering, sorting, and pagination (`?status=active&sort=-created_at`), and JSON request bodies for `POST`, `PUT`, and `PATCH`.

* Enforce strict schema validation at the API boundary (e.g., Pydantic or JSON Schema) to reject malformed payloads with `422 Unprocessable Entity` or `400 Bad Request`.

* Use `camelCase` or `snake_case` consistently across all JSON request and response payloads, and format timestamps in ISO 8601 UTC (`2026-12-07T09:20:00Z`).

## 4. Standard Response Envelopes and Status Codes

* Return accurate HTTP status codes: `200 OK` (success), `201 Created` (with `Location` header), `204 No Content` (successful delete), `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `409 Conflict`, and `429 Too Many Requests`.

* Return a consistent JSON structure for collection responses containing items and pagination metadata.

```json
{
  "data": [
    {
      "id": "ord_1024",
      "status": "completed",
      "total_amount": 49.99,
      "created_at": "2026-12-07T09:20:00Z"
    }
  ],
  "pagination": {
    "next_cursor": "eyJpZCI6MTAyNH0=",
    "has_more": true
  }
}
```

## 5. Standardized Error Handling

* Use a uniform error response format across all endpoints, following RFC 9457 (Problem Details for HTTP APIs), so clients can parse failures programmatically.

* Include a machine-readable error code, a human-readable summary, and field-level validation details without exposing internal stack traces or database details.

```json
{
  "type": "https://api.example.com/errors/validation-error",
  "title": "Invalid Request Parameters",
  "status": 422,
  "detail": "One or more request fields failed validation.",
  "errors": [
    {
      "field": "email",
      "message": "Must be a valid email address."
    }
  ]
}
```

## 6. Pagination, Filtering, and Sorting

* Always paginate collection endpoints; never return unbounded lists.

* Prefer cursor-based pagination (`?cursor=...&limit=50`) for large or frequently updated datasets, and offset pagination (`?page=1&limit=20`) only for small, static datasets.

* Support explicit sorting (`?sort=-created_at,id`) and field filtering (`?status=pending&min_total=100`) on indexed fields.

## 7. Authentication, Authorization, and Rate Limiting

* Authenticate requests using standard headers such as `Authorization: Bearer <token>` over HTTPS; never pass API keys or tokens in URL query parameters.

* Enforce idempotency on state-changing `POST` and `PATCH` operations using an `Idempotency-Key` header to prevent duplicate transactions on network retries.

* Protect endpoints with rate limiting and return `429 Too Many Requests` along with `Retry-After`, `X-RateLimit-Limit`, and `X-RateLimit-Remaining` headers.

## 8. OpenAPI Specification and Documentation Standards

* Maintain an up-to-date OpenAPI 3.1 specification generated directly from code annotations and schemas so documentation never drifts from implementation.

* Document every endpoint with a concise summary, authentication requirements, parameter constraints, realistic request/response examples, and all possible error status codes.

* Include a quickstart section in API documentation covering base URLs, authentication flow, pagination mechanics, and rate-limit handling.

```python
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="Orders API", version="1.0.0")

class OrderCreate(BaseModel):
    item_id: str = Field(..., examples=["itm_987"])
    quantity: int = Field(..., ge=1, le=100, examples=[2])

class OrderResponse(BaseModel):
    id: str
    item_id: str
    quantity: int

@app.post(
    "/api/v1/orders",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new order",
    responses={404: {"description": "Item not found"}},
)
def create_order(payload: OrderCreate) -> OrderResponse:
    """Create an order for an existing catalog item."""
    if payload.item_id == "missing":
        raise HTTPException(status_code=404, detail="Item not found")
    return OrderResponse(id="ord_1024", item_id=payload.item_id, quantity=payload.quantity)
```