# Software Architecture Guidelines

## 1. Architectural Principles

* **Separation of Concerns:** Divide systems into distinct layers or modules where each component addresses a single technical or business responsibility.
* **High Cohesion, Low Coupling:** Group closely related functionality together while minimizing direct dependencies between separate modules.
* **Design for Failure:** Assume external services, networks, and databases will fail; implement timeouts, retries with exponential backoff, and circuit breakers.
* **Evolutionary Design:** Avoid premature optimization and over-engineering; build modular interfaces that allow components to evolve independently.

```
# Layered Dependency Flow (Top-Down)
[ API / Presentation Layer ]
            │
            ▼
[ Application / Service Layer ]
            │
            ▼
[ Domain / Business Logic Layer ]
            ▲
            │ (Implements Interfaces)
[ Infrastructure / Data Access Layer ]
```

## 2. Layered & Clean Architecture

* Isolate core business rules in a **Domain Layer** with zero dependencies on frameworks, databases, or external APIs.
* Use an **Application Layer** (use cases/services) to orchestrate workflows between domain entities and external interfaces.
* Implement database queries, message brokers, and third-party HTTP clients in an **Infrastructure Layer** using dependency inversion (interfaces/protocols).

```python
from typing import Protocol

class UserRepository(Protocol):
    def get_by_id(self, user_id: int) -> dict | None: ...

class UserService:
    def __init__(self, repo: UserRepository) -> None:
        self._repo = repo

    def fetch_profile(self, user_id: int) -> dict:
        user = self._repo.get_by_id(user_id)
        if not user:
            raise ValueError("User not found")
        return user
```

## 3. API Design & Communication

* Design stateless RESTful APIs using resource-oriented URLs (`/v1/orders/{order_id}`), standard HTTP verbs (`GET`, `POST`, `PUT`, `DELETE`), and accurate HTTP status codes (`200`, `201`, `400`, `401`, `404`, `500`).
* Version public APIs explicitly (e.g., via URL prefix `/v1/`) to prevent breaking existing clients during updates.
* Enforce pagination (`limit`/`offset` or cursor-based), filtering, and strict payload validation on all list and mutation endpoints.
* Use asynchronous event-driven messaging (queues/pub-sub) for long-running tasks or cross-service side effects to keep request latency low.

## 4. Data Management & Persistence

* Assign a single source of truth (database or service) for every domain entity; never allow multiple services to write directly to the same database tables.
* Manage all schema changes using version-controlled, reversible database migrations (e.g., Alembic).
* Index foreign keys and frequently queried columns, and avoid `N+1` query patterns by using eager loading or batch queries.
* Use database transactions (`ACID`) to guarantee consistency across multi-step write operations.

## 5. Scalability & Performance

* Keep application instances completely stateless by storing session data, caches, and uploaded files in external stores (e.g., Redis, S3) to enable horizontal scaling.
* Implement caching (`Cache-Aside` pattern) with explicit Time-To-Live (TTL) values for read-heavy, infrequently changing data.
* Offload CPU-intensive or I/O-heavy background jobs (email delivery, report generation, embeddings) to dedicated worker queues.

```python
import json
from typing import Any

def get_cached_data(cache_client: Any, key: str, fetch_fn: callable, ttl: int = 300) -> dict:
    cached = cache_client.get(key)
    if cached:
        return json.loads(cached)
    data = fetch_fn()
    cache_client.setex(key, ttl, json.dumps(data))
    return data
```

## 6. Security Architecture

* Enforce **Defense in Depth**: apply authentication, authorization, input validation, and rate limiting at the API gateway and service layers.
* Apply the **Principle of Least Privilege** to all database users, IAM roles, and service-to-service API tokens.
* Terminate TLS at the ingress/load balancer and encrypt sensitive data at rest and in transit.
* Centralize identity management using standard protocols (OAuth 2.0, OpenID Connect, JWT) with short-lived access tokens.

## 7. Observability & Operations

* Implement the three pillars of observability: structured JSON **Logs**, time-series **Metrics** (latency, error rate, throughput), and **Distributed Tracing** using a shared `correlation_id` across service boundaries.
* Expose standardized health check endpoints (`/health/live` for liveness and `/health/ready` for dependency readiness) for container orchestrators.
* Externalize all environment-specific configuration using environment variables following the Twelve-Factor App methodology.

## 8. Microservices vs. Modular Monolith

* Default to a **Modular Monolith** for new projects where domain boundaries are still evolving, keeping strict internal module interfaces.
* Extract a **Microservice** only when a component requires independent scaling, separate deployment lifecycles, or distinct technology stacks.
* Avoid distributed monoliths: if two services must always be deployed together or share synchronous call chains for every request, merge them.

## 9. Architectural Anti-Patterns

* **Big Ball of Mud:** Unstructured codebase lacking clear module boundaries, leading to tangled dependencies.
* **Shared Database Integration:** Multiple services reading and writing to the same schema, creating tight coupling and schema lock-in.
* **Synchronous Call Chains:** Deep chains of blocking HTTP calls (`Service A -> B -> C -> D`) that amplify latency and cause cascading failures.
* **Leaky Abstractions:** Exposing ORM models, SQL errors, or third-party SDK types directly in public API responses or domain interfaces.