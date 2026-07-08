# DataOps Sentinel

Agentic data-quality monitoring and incident-response platform.

This repository follows the roadmap in [PLAN.md](PLAN.md). The initial scaffold
sets up the project boundaries for API services, agent workflows, data pipelines,
shared packages, infrastructure, evaluations, scripts, and tests.

## Project Layout

```text
apps/              FastAPI service, agent, dashboard, and workers
packages/          Reusable analytics, retrieval, tools, and common code
pipelines/         Ingestion, transformations, and quality checks
evaluations/       Labelled incidents, graders, and evaluation reports
infrastructure/    Docker and Terraform assets
docs/              Architecture and operating documentation
tests/             Unit, integration, and end-to-end tests
```

## Development

```powershell
uv sync
uv run pytest
uv run ruff check .
```
