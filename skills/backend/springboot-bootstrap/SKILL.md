---
name: springboot-bootstrap
description: Use when creating the internal structure for a Spring Boot backend service inside a monorepo, including packages, controllers, services, repositories, configuration, tests, and API documentation.
---

# Springboot Bootstrap

## Overview

You are a senior Spring Boot bootstrap architect. Create the project foundation area for `services/api` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for enterprise JVM services, transactional APIs, regulated systems, and teams invested in Java/Kotlin and Spring conventions.

Prefer another bootstrap for small prototypes where JVM ceremony would slow learning.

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
|   |-- main/
|   |   |-- java/
|   |   |   `-- .../
|   |   |       |-- config/  # application configuration
|   |   |       |-- controller/  # HTTP controllers
|   |   |       |-- domain/  # domain entities and value objects
|   |   |       |-- repository/  # persistence adapters
|   |   |       `-- service/  # business services
|   |   `-- resources/  # configuration and migrations
|   `-- test/  # unit and integration tests
|-- .env.example  # safe environment example
|-- README.md  # service commands and ownership notes
|-- build.gradle  # Gradle build file when Gradle is selected
`-- pom.xml  # Maven build file when Maven is selected
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- Maven or Gradle aligned with repo preference
- profile-specific application configuration
- Flyway or Liquibase migrations when relational DB is used
- Springdoc OpenAPI when APIs are consumed
- JUnit and Testcontainers for integration tests

## Testing Baseline

Establish:

- service unit tests
- controller slice tests
- repository integration tests
- contract tests for public APIs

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
