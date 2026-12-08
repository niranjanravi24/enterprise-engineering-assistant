# Python Coding Standards

## 1. Naming Conventions
* Use `snake_case` for variables, functions, methods, and module names.
* Use `PascalCase` for class names and custom exceptions.
* Use `UPPER_CASE` for module-level constants.
* Prefix internal or non-public attributes and helper functions with a single leading underscore (`_internal_helper`).

```python
MAX_RETRIES = 3

class PaymentProcessor:
    def __init__(self, api_key: str) -> None:
        self._api_key = api_key

    def process_transaction(self, user_id: int, amount: float) -> bool:
        return True
```

## 2. Code Formatting and PEP 8
* Indent code blocks using 4 spaces per indentation level; never mix tabs and spaces.
* Limit lines to 79–88 characters (88 characters is the standard for Black and Ruff).
* Separate top-level function and class definitions with two blank lines, and methods inside a class with one blank line.
* Group imports at the top of the file in three blocks separated by a blank line: standard library, third-party libraries, and local application modules.

```python
import os
from typing import Optional

import requests

from app.config import settings
```

## 3. Functions and Modular Programming
* Design each function to follow the Single Responsibility Principle, performing one clear, well-defined task.
* Keep functions concise (under 30–40 lines) and avoid deeply nested conditionals by using early returns (guard clauses).
* Organize related functions and classes into focused modules and packages to prevent circular imports.

```python
def calculate_discount(price: float, is_member: bool) -> float:
    if price <= 0:
        return 0.0
    if not is_member:
        return price
    return price * 0.9
```

## 4. Object-Oriented Programming and SOLID Principles
* Favor composition over deep inheritance hierarchies to keep classes decoupled and testable.
* Apply SOLID principles: depend on abstractions (`abc.ABC` or `typing.Protocol`) rather than concrete implementations, and segregate large interfaces into smaller, role-specific ones.
* Use `@dataclass` for classes primarily designed to hold structured state.

```python
from dataclasses import dataclass
from typing import Protocol

class Notifier(Protocol):
    def send(self, message: str) -> None: ...

@dataclass
class AlertService:
    notifier: Notifier

    def trigger(self, text: str) -> None:
        self.notifier.send(text)
```

## 5. Exception Handling
* Catch specific exception types rather than using bare `except:` or broad `except Exception:`.
* Never silently swallow exceptions with an empty `pass` block; log the error or re-raise it with context (`raise CustomError(...) from exc`).
* Use context managers (`with` statements) to guarantee deterministic cleanup of files, locks, and network connections.

```python
def read_config(path: str) -> str:
    try:
        with open(path, mode="r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError as exc:
        raise RuntimeError(f"Missing configuration file: {path}") from exc
```

## 6. Logging Practices
* Use Python's built-in `logging` module instantiated per module (`logger = logging.getLogger(__name__)`) instead of `print()`.
* Apply appropriate severity levels: `DEBUG` for diagnostics, `INFO` for lifecycle milestones, `WARNING` for recoverable anomalies, `ERROR` for failed operations, and `CRITICAL` for system-wide failures.
* Never log secrets, passwords, API keys, or personally identifiable information (PII).

```python
import logging

logger = logging.getLogger(__name__)

def authenticate_user(username: str, is_valid: bool) -> None:
    if not is_valid:
        logger.warning("Failed login attempt for user=%s", username)
        return
    logger.info("User authenticated successfully: user=%s", username)
```

## 7. Type Hints and Documentation
* Annotate all function signatures (parameters and return types) and complex variables using standard `typing` syntax and built-in generics (`list[str]`, `dict[str, int]`, `str | None`).
* Write PEP 257 compliant docstrings (`"""Summary line."""`) for all public modules, classes, and functions explaining purpose, arguments, and exceptions.
* Use inline comments sparingly to explain *why* non-obvious logic exists, not *what* the code literally does.

```python
def fetch_user_emails(user_ids: list[int]) -> dict[int, str]:
    """Retrieve a mapping of user IDs to verified email addresses."""
    return {uid: f"user{uid}@example.com" for uid in user_ids}
```

## 8. Security Best Practices
* Store API keys, database credentials, and tokens in environment variables or a secrets manager; never hardcode secrets in source code.
* Validate and sanitize all external inputs at system boundaries using schemas such as Pydantic.
* Prevent SQL injection by using parameterized queries or an ORM instead of string interpolation.

```python
import os
from pydantic import BaseModel, EmailStr

API_SECRET = os.environ["SERVICE_API_SECRET"]

class UserPayload(BaseModel):
    username: str
    email: EmailStr
```

## 9. Testing with pytest
* Name test files `test_*.py` and test functions `test_<unit>_<scenario>_<expected_outcome>`.
* Keep unit tests isolated, deterministic, and independent of external network or database state using `pytest` fixtures and `unittest.mock`.
* Cover normal execution paths, boundary values, and error conditions using `@pytest.mark.parametrize`.

```python
import pytest

@pytest.mark.parametrize(
    ("price", "member", "expected"),
    [(100.0, True, 90.0), (100.0, False, 100.0), (0.0, True, 0.0)],
)
def test_calculate_discount_cases(price: float, member: bool, expected: float) -> None:
    assert calculate_discount(price, member) == expected
```

## 10. Common Coding Mistakes and Anti-Patterns
* **Mutable Default Arguments:** Never use mutable objects (`[]`, `{}`) as default parameter values; default to `None` and initialize inside the function.
* **Global Mutable State:** Avoid module-level mutable globals that create hidden dependencies and thread-safety bugs.
* **God Classes and Long Functions:** Split classes or functions handling multiple unrelated responsibilities into cohesive components.

```python
def append_item(item: str, target: list[str] | None = None) -> list[str]:
    if target is None:
        target = []
    target.append(item)
    return target
```