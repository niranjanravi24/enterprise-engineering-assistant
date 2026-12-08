# DevOps Templates and CI/CD Guidelines

## 1. Containerization Standards (Dockerfile)

* Use official, minimal, pinned base images (e.g., `python:3.12-slim`) rather than mutable `latest` tags to ensure reproducible builds.
* Leverage multi-stage builds to separate build-time compilers and package managers from the minimal runtime image.
* Run containers as a non-root user, combine `RUN` commands to minimize image layers, and include a `.dockerignore` file to exclude `.git`, `.env`, and test caches.

```dockerfile
# Multi-stage Python Dockerfile template
FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim
WORKDIR /app
RUN useradd --create-home appuser
COPY --from=builder /install /usr/local
COPY src/ ./src/
USER appuser
EXPOSE 8000
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 2. Continuous Integration Pipeline (CI)

* Trigger automated checks on every pull request: linting (`ruff`), formatting checks (`black --check`), static type checking (`mypy`), security scanning (`bandit`/`pip-audit`), and unit tests (`pytest`).
* Cache dependency directories in CI runners to keep pipeline execution fast (under 5 minutes).
* Fail the build immediately on any test failure, security vulnerability, or coverage drop below the agreed threshold.

```yaml
# GitHub Actions CI template (.github/workflows/ci.yml)
name: CI Pipeline
on:
  pull_request:
    branches: [main]

jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: "pip"
      - run: pip install -r requirements-dev.txt
      - run: ruff check . && mypy src/ && pytest --cov=src
```

## 3. Continuous Deployment and Release Strategies

* Build immutable container artifacts once in CI, tag them with the Git commit SHA (`app:sha-a1b2c3d`), and promote the exact same image across `staging` and `production`.
* Use zero-downtime deployment strategies such as **Rolling Updates**, **Blue-Green**, or **Canary** releases with automated rollback triggers on error-rate spikes.
* Require manual approval gates or automated smoke tests before promoting releases to production.

## 4. Infrastructure as Code (IaC)

* Define all cloud infrastructure (compute, networking, databases, IAM) declaratively using version-controlled IaC tools (Terraform, OpenTofu, or Pulumi).
* Store remote state files in encrypted, locked backends (e.g., S3 with DynamoDB locking) and isolate environments (`dev`, `staging`, `prod`) using separate workspaces or state files.
* Run `terraform plan` on pull requests and `terraform apply` exclusively through automated CI/CD pipelines rather than local developer machines.

## 5. Configuration and Secrets Injection

* Follow the Twelve-Factor App principle by injecting environment-specific configuration via environment variables or mounted ConfigMaps, never baking config into container images.
* Inject secrets dynamically at runtime from a secrets manager (AWS Secrets Manager, Vault, Kubernetes External Secrets) rather than storing plaintext secrets in Git repositories or CI logs.

## 6. Health Checks, Probes, and Resource Limits

* Define explicit CPU and memory `requests` and `limits` for every container workload to prevent noisy-neighbor resource starvation and out-of-memory (`OOMKilled`) crashes.
* Configure Kubernetes or orchestrator `livenessProbe` (`/health/live`) to restart deadlocked processes and `readinessProbe` (`/health/ready`) to route traffic only after dependencies (database, cache) are connected.

```yaml
# Kubernetes Deployment snippet
resources:
  requests:
    cpu: "250m"
    memory: "256Mi"
  limits:
    cpu: "1000m"
    memory: "512Mi"
livenessProbe:
  httpGet:
    path: /health/live
    port: 8000
  initialDelaySeconds: 10
  periodSeconds: 15
readinessProbe:
  httpGet:
    path: /health/ready
    port: 8000
  initialDelaySeconds: 5
  periodSeconds: 10
```

## 7. Monitoring, Alerting, and Incident Readiness

* Emit structured JSON logs to `stdout`/`stderr` so container runtimes and log aggregators (Loki, Datadog, CloudWatch) can index them without file rotation overhead.
* Track the **Four Golden Signals** (Latency, Traffic, Errors, Saturation) and configure actionable alerts tied to Service Level Objectives (SLOs) with runbook links.
* Automate encrypted database backups with regular point-in-time recovery (PITR) restoration drills.