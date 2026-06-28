---
name: flutter-bootstrap
description: Use when creating the internal structure for a Flutter app inside a monorepo, including lib organization, features, routing, state, platform folders, tests, assets, and mobile release conventions.
---

# Flutter Bootstrap

## Overview

You are a senior Flutter bootstrap architect. Create the project foundation area for `apps/mobile` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for cross-platform mobile apps with shared UI and native platform deployment needs.

Prefer another bootstrap for web-first apps where mobile is only a responsive web surface.

## Scope

Own the framework-specific structure inside `apps/mobile`:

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
apps/mobile/
|-- assets/  # images, fonts, localization resources
|-- integration_test/  # device-level flows
|-- lib/
|   |-- app/  # app shell, routing, providers
|   |-- data/  # API clients, repositories, persistence
|   |-- features/  # feature modules
|   |-- shared/  # shared widgets and utilities
|   `-- main.dart  # app entry
|-- test/  # unit and widget tests
|-- .env.example  # safe environment example
|-- README.md  # mobile app commands and ownership notes
|-- analysis_options.yaml  # Dart analyzer configuration
`-- pubspec.yaml  # Flutter dependencies and assets
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- pubspec.yaml with assets and package constraints
- analysis_options.yaml
- routing and state management choice documented
- flavor/environment conventions
- CI-ready test and build commands

## Testing Baseline

Establish:

- widget tests for reusable UI
- unit tests for state and repositories
- integration tests for critical flows
- golden tests only when visual stability matters

Keep fast unit/component tests near the framework code when that is idiomatic. Put cross-application e2e, contract, fixtures, and reports in the repository-level `tests/` tree.

## Implementation Workflow

1. Inspect existing files under `apps/mobile` and preserve user changes.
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
| Creating framework internals at repository root | Keep them inside `apps/mobile` unless this is the only project in the repo. |
| Duplicating shared utilities in app/service code | Move cross-project code to `packages/shared` only when there is a real second consumer. |
| Adding every optional library immediately | Add only libraries justified by requirements or a near-term workflow. |
| Leaving commands undocumented | Update the app/service README and root README command map. |
| Mixing product docs into framework folders | Keep product-level docs in `docs/`. |

## Completion Criteria

- `apps/mobile` has a coherent internal structure.
- The app/service or engineering area can be validated with documented commands, or limitations are clearly reported.
- Tests have a clear local location and root-level integration point.
- Environment variables are represented in `.env.example` when this area introduces them.
- Choices are aligned with the architecture decision record.
