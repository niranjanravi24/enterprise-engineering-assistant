# Reusable Components and Shared Libraries Guidelines

## 1. Component Design Principles

* Design components around a single, well-defined responsibility with high cohesion and minimal external coupling.

* Build components to be stateless whenever possible; pass required state explicitly via arguments or configuration objects rather than relying on hidden globals.

* Favor composition and dependency injection over rigid inheritance so consumers can swap implementations without modifying component internals.

## 2. Clean Public Interfaces and Encapsulation

* Expose a minimal, intuitive public API (`__all__` in Python modules or explicit index exports) and keep internal helpers private (`_helper`).

* Accept narrow, well-typed inputs (interfaces, `Protocol` classes, or primitives) and return standardized data structures rather than framework-specific objects.

* Hide implementation details (e.g., underlying HTTP clients, caching backends, or serialization formats) behind stable abstractions so internals can evolve without breaking callers.

```python
from typing import Protocol

__all__ = ["CacheBackend", "RateLimiter"]

class CacheBackend(Protocol):
    def get(self, key: str) -> str | None: ...
    def set(self, key: str, value: str, ttl_seconds: int) -> None: ...

class RateLimiter:
    def __init__(self, cache: CacheBackend, max_requests: int, window_seconds: int) -> None:
        self._cache = cache
        self._max_requests = max_requests
        self._window_seconds = window_seconds

    def is_allowed(self, client_id: str) -> bool:
        current = int(self._cache.get(client_id) or 0)
        if current >= self._max_requests:
            return False
        self._cache.set(client_id, str(current + 1), self._window_seconds)
        return True
```

## 3. Configuration and Extensibility

* Inject environment-specific settings (timeouts, retry counts, endpoints, feature flags) at initialization rather than reading `os.environ` directly inside reusable modules.

* Provide sensible, safe defaults for optional configuration parameters while allowing callers to override them.

* Support extensibility through hooks, callbacks, or strategy patterns instead of adding domain-specific conditional branches (`if service == "billing":`) inside shared code.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class RetryConfig:
    max_attempts: int = 3
    base_delay_seconds: float = 0.5
    max_delay_seconds: float = 10.0
```

## 4. Error Handling in Shared Components

* Define a dedicated base exception hierarchy for the component (e.g., `ComponentError` -> `ConnectionTimeoutError`, `ValidationFailedError`) rather than raising generic `Exception` or `RuntimeError`.

* Translate low-level third-party library exceptions into the component's domain exceptions so consumers do not couple to underlying dependencies.

* Avoid side effects such as calling `sys.exit()`, printing to stdout, or configuring global logging handlers inside library code; emit logs via a module-level `logging.getLogger(__name__)`.

```python
class StorageClientError(Exception):
    """Base exception for storage client failures."""

class ObjectNotFoundError(StorageClientError):
    """Raised when a requested object key does not exist."""
```

## 5. Versioning and Backward Compatibility

* Version shared packages using Semantic Versioning (`MAJOR.MINOR.PATCH`): increment `MAJOR` for breaking API changes, `MINOR` for backward-compatible additions, and `PATCH` for bug fixes.

* Deprecate outdated methods or parameters using `warnings.warn(..., DeprecationWarning)` across at least one minor release before removal.

* Maintain a concise `CHANGELOG.md` documenting breaking changes, new features, and migration steps for every release.

## 6. Dependency Hygiene and Packaging

* Keep third-party dependencies to an absolute minimum to prevent version conflicts across consuming applications.

* Specify flexible version ranges in shared libraries (`pydantic>=2.0,<3.0`) rather than exact pins (`==`), reserving exact lockfiles for deployable applications.

* Package reusable modules with standard metadata (`pyproject.toml`), typed markers (`py.typed`), and clear entry points.

## 7. Testing and Documentation for Reusability

* Achieve high unit test coverage across all public methods, edge cases, default configurations, and error paths without requiring live external services.

* Provide contract tests or fake/in-memory implementations (e.g., `InMemoryCacheBackend`) alongside protocols so downstream consumers can easily test their own integrations.

* Include a concise `README.md` with installation instructions, minimal copy-pasteable quickstart examples, configuration reference tables, and documented exceptions.