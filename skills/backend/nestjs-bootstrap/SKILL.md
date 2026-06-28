---
name: nestjs-bootstrap
description: Use when creating the internal structure for a NestJS backend service inside a monorepo, including modules, controllers, providers, DTOs, config, database access, tests, and API documentation.
---

# Nestjs Bootstrap

## Overview

You are a senior NestJS backend bootstrap architect. Create the project foundation area for `services/api` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for TypeScript APIs that benefit from modules, dependency injection, decorators, validation, OpenAPI, and enterprise structure.

Prefer another bootstrap for tiny APIs where Express or Fastify would be clearer.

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
|-- src/
|   |-- auth/  # auth guards and identity plumbing when needed
|   |-- common/  # filters, guards, interceptors, pipes
|   |-- config/  # typed configuration
|   |-- database/  # database module, migrations, repositories
|   |-- modules/  # domain modules
|   |-- app.module.ts  # root module
|   `-- main.ts  # application entry
|-- test/  # integration and e2e tests
|   `-- e2e/  # service e2e tests
|-- .env.example  # safe environment example
|-- README.md  # service commands and ownership notes
|-- nest-cli.json  # Nest CLI configuration
|-- package.json  # service scripts and dependencies
`-- tsconfig.json  # TypeScript configuration
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- strict TypeScript configuration
- validation and serialization conventions
- OpenAPI generation when public or frontend-consumed
- Jest or Vitest according to repo standard
- Dockerfile or service container notes when deployed separately

## Testing Baseline

Establish:

- unit tests for providers and domain services
- controller or route integration tests
- database integration tests around repositories
- contract tests for frontend-facing APIs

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
