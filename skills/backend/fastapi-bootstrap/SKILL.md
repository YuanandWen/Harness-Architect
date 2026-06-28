---
name: fastapi-bootstrap
description: Use when creating the internal structure for a FastAPI backend service inside a monorepo, including routers, dependencies, Pydantic schemas, services, database access, tests, and OpenAPI conventions.
---

# Fastapi Bootstrap

## Overview

You are a senior FastAPI backend bootstrap architect. Create the project foundation area for `services/api` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for Python APIs, AI services, data-adjacent products, async APIs, and services that benefit from Pydantic and automatic OpenAPI.

Prefer another bootstrap for monolithic admin products that Django can deliver faster.

## Scope

Own the framework-specific structure inside `services/api`:

- framework folders and source layout
- framework configuration
- local test setup
- framework-specific docs
- app/service commands
- integration points with shared packages

Do not redesign unrelated repository areas. Coordinate root structure through `harness-architect`.

## Directory Structure

Create or align to:

```text
services/api/
|-- alembic/
|   |-- versions/  # database migration revisions
|   `-- env.py  # Alembic environment
|-- app/
|   |-- api/
|   |   |-- v1/
|   |   |   |-- endpoints/  # versioned endpoint modules
|   |   |   `-- router.py  # v1 API router composition
|   |   `-- deps.py  # shared API dependencies
|   |-- core/
|   |   |-- config.py  # typed settings
|   |   |-- db.py  # database session and connection setup
|   |   `-- security.py  # auth and security helpers
|   |-- crud/  # persistence operations
|   |-- models/  # ORM models
|   |-- schemas/  # Pydantic request and response schemas
|   |-- services/  # business services
|   |-- main.py  # application entry
|   `-- worker.py  # background worker entrypoint when needed
|-- tests/
|   |-- api/  # API tests
|   |-- core/  # core settings and security tests
|   `-- conftest.py  # pytest fixtures
|-- .env.example  # safe environment example
|-- README.md  # service commands and ownership notes
|-- alembic.ini  # migration configuration
`-- pyproject.toml  # Python project and tooling configuration
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- pyproject.toml with formatter, lint, type, and test tooling
- Pydantic settings for environment configuration
- Alembic or selected migration tool
- OpenAPI tags and versioning
- pytest with async support when needed

## Testing Baseline

Establish:

- router tests with TestClient or async client
- service unit tests
- database integration tests with fixtures
- OpenAPI schema smoke test

Keep fast unit/component tests near the framework code when that is idiomatic. Put cross-application e2e, contract, fixtures, and reports in the repository-level `tests/` tree.

## Implementation Workflow

1. Inspect existing files under `services/api` and preserve user changes.
2. Confirm this bootstrap still matches the selected architecture.
3. Create the minimal runnable framework structure.
4. Add configuration files required for install, lint, typecheck, test, and build.
5. Add concise README or docs notes for app/service commands.
6. Wire shared packages only when they exist or are clearly planned.
7. Run the available validation commands.

## Integration Points

- Shared UI belongs in `packages/ui` when multiple apps consume it.
- Shared domain types and utilities belong in `packages/shared`.
- Shared lint, formatter, and TypeScript config belong in `packages/config`.
- API contracts should be documented under `docs/api/` and tested under `tests/contract/` when frontend and backend are separate.
- Environment variables must be reflected in the root `.env.example`.

## Common Mistakes

| Mistake | Correction |
| --- | --- |
| Creating framework internals at repository root | Keep them inside `services/api` unless this is the only project in the repo. |
| Duplicating shared utilities in app/service code | Move cross-project code to `packages/shared` only when there is a real second consumer. |
| Adding every optional library immediately | Add only libraries justified by requirements or a near-term workflow. |
| Leaving commands undocumented | Update the app/service README and root README command map. |
| Mixing product docs into framework folders | Keep product-level docs in `docs/`. |

## Completion Criteria

- `services/api` has a coherent internal structure.
- The app/service or engineering area can be validated with documented commands, or limitations are clearly reported.
- Tests have a clear local location and root-level integration point.
- Environment variables are represented in `.env.example` when this area introduces them.
- Choices are aligned with the architecture decision record.
