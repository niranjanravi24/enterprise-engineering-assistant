# Application Security Policies and Guidelines

## 1. Secrets and Credential Management

* Store all API keys, database passwords, signing secrets, and encryption keys in environment variables or a dedicated secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault); never hardcode secrets in source code or commit `.env` files to version control.

* Rotate cryptographic keys, service tokens, and database credentials on a regular schedule and immediately upon suspected exposure.

* Redact or mask sensitive fields (`password`, `token`, `authorization`, `secret`, PII) before writing logs, error reports, or telemetry events.

```
import os
from functools import lru_cache

@lru_cache(maxsize=1)
def get_database_url() -> str:
    url = os.getenv("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL environment variable is not configured.")
    return url

```

## 2. Authentication and Session Security

* Enforce strong password hashing using adaptive, salted algorithms such as Argon2id or bcrypt; never use MD5, SHA-1, or unsalted SHA-256 for passwords.

* Use short-lived access tokens (15–60 minutes) paired with revocable refresh tokens, and validate token signatures, expiration (`exp`), issuer (`iss`), and audience (`aud`) on every request.

* Store web session identifiers in `HttpOnly`, `Secure`, and `SameSite=Strict` (or `Lax`) cookies to mitigate XSS and CSRF attacks.

## 3. Authorization and Access Control

* Enforce the **Principle of Least Privilege** across all user roles, API tokens, database accounts, and cloud IAM policies.

* Perform server-side authorization checks on every protected resource access (preventing Insecure Direct Object References / IDOR) rather than relying solely on frontend visibility or unverified client claims.

* Default to denying access (`deny-by-default`) when permissions are missing or ambiguous.

```
def ensure_resource_owner(current_user_id: str, resource_owner_id: str, is_admin: bool = False) -> None:
    if not is_admin and current_user_id != resource_owner_id:
        raise PermissionError("Access denied: insufficient permissions for this resource.")

```

## 4. Input Validation and Injection Prevention

* Treat all external input (HTTP bodies, query parameters, headers, webhooks, uploaded files) as untrusted and validate strictly against allowlists and type schemas at the application boundary.

* Prevent SQL injection exclusively through parameterized queries or ORM query builders; never construct SQL statements using string concatenation or f-strings.

* Prevent command injection by avoiding `shell=True` in subprocess calls and passing argument lists directly.

```
import subprocess

# Safe: passes arguments as a list without invoking a shell
def check_file_status(filepath: str) -> str:
    result = subprocess.run(["ls", "-l", filepath], capture_output=True, text=True, check=True)
    return result.stdout

```

## 5. Data Protection and Cryptography

* Enforce TLS 1.2 or higher (`HTTPS`) for all external and internal network communications; disable insecure cipher suites and unencrypted HTTP endpoints.

* Encrypt sensitive data at rest (databases, object storage, backups) using AES-256 with managed encryption keys.

* Use cryptographically secure random number generators (`secrets` module in Python) for generating tokens, OTPs, and session IDs; never use the `random` module for security-sensitive values.

```
import secrets

def generate_api_token() -> str:
    return secrets.token_urlsafe(32)

```

## 6. File Upload and Deserialization Security

* Validate uploaded files by inspecting MIME types and magic bytes, enforcing strict file size limits, and storing uploads outside the executable web root with randomized filenames.

* Never deserialize untrusted data using `pickle`, `yaml.load()` (without `SafeLoader`), or `eval()`; use safe formats such as JSON (`json.loads`).

* Prevent path traversal attacks by resolving canonical file paths and verifying they reside within an allowed base directory.

## 7. API Security and Rate Limiting

* Apply rate limiting and request size caps at the API gateway or middleware layer to protect against brute-force login attempts and Denial-of-Service (DoS) attacks.

* Configure restrictive Cross-Origin Resource Sharing (`CORS`) policies specifying explicit trusted origins rather than wildcard `*` on authenticated endpoints.

* Include standard security response headers (`Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `Content-Security-Policy`).

## 8. Dependency and Supply Chain Security

* Pin exact dependency versions in lockfiles (`requirements.lock`, `poetry.lock`, `uv.lock`) and verify package hashes in CI/CD pipelines.

* Run automated vulnerability scanners (`pip-audit`, `bandit`, `trivy`, Dependabot) on every pull request to detect known CVEs and insecure code patterns.

* Remove unused packages and build minimal container images using non-root runtime users.