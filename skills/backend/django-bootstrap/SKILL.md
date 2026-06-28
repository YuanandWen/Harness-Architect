---
name: django-bootstrap
description: Use when creating the internal structure for a Django backend or full-stack service inside a monorepo, including apps, settings, URLs, models, migrations, admin, tests, and API/docs conventions.
---

# Django Bootstrap

## Overview

You are a senior Django bootstrap architect. Create the project foundation area for `services/api` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for database-backed products, admin-heavy systems, content workflows, and teams that benefit from Django's batteries-included model.

Prefer another bootstrap for small API-only services where FastAPI or Flask would be lighter.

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
|-- apps/  # domain Django apps
|   |-- api/  # API routing when separated
|   `-- common/  # shared model and utility code
|-- config/  # settings, URLs, ASGI/WSGI
|-- requirements/  # dependency files when not using pyproject
|-- static/  # service-owned static files
|-- templates/  # server-rendered templates when needed
|-- tests/  # unit and integration tests
|-- .env.example  # safe environment example
|-- README.md  # service commands and ownership notes
|-- manage.py  # Django management entry
`-- pyproject.toml  # Python project and tooling configuration when selected
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- split settings for local, test, and production
- Django REST Framework when API-first
- migration and seed data conventions
- pytest-django or Django test runner
- OpenAPI docs when APIs are consumed externally

## Testing Baseline

Establish:

- model and manager tests
- view/API tests
- permission and auth tests
- migration smoke checks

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
