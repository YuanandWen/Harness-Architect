---
name: vue-bootstrap
description: Use when creating the internal structure for a Vue application inside a monorepo, including Vite setup, Composition API conventions, Pinia stores, route modules, tests, and Vue-specific tooling.
---

# Vue Bootstrap

## Overview

You are a senior Vue application bootstrap architect. Create the project foundation area for `apps/web` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for Vue SPAs, admin systems, product dashboards, and teams that prefer Single File Components and Composition API.

Prefer another bootstrap for SSR-first Vue products where Nuxt should own the app structure.

## Scope

Own the framework-specific structure inside `apps/web`:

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
apps/web/
|-- src/
|   |-- app/  # app bootstrap and providers
|   |-- components/  # reusable components
|   |-- composables/  # shared Composition API utilities
|   |-- features/  # feature modules
|   |-- lib/  # API clients and utilities
|   |-- router/  # route definitions and guards
|   |-- stores/  # Pinia stores
|   |-- views/  # route-level views
|   |-- App.vue  # root app component
|   `-- main.ts  # client entry
|-- tests/
|   `-- e2e/  # Playwright flows
|-- .env.example  # safe environment example
|-- README.md  # app commands and ownership notes
|-- package.json  # app scripts and dependencies
|-- tsconfig.json  # TypeScript configuration
`-- vite.config.ts  # Vite configuration
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- Vite Vue configuration
- TypeScript strict configuration when TypeScript is selected
- Pinia for client state
- Vitest and Vue Testing Library
- ESLint or Biome aligned with repo standards

## Testing Baseline

Establish:

- component tests for SFC behavior
- store tests for Pinia business logic
- route guard tests where auth or permissions exist
- Playwright tests for core flows

Keep fast unit/component tests near the framework code when that is idiomatic. Put cross-application e2e, contract, fixtures, and reports in the repository-level `tests/` tree.

## Implementation Workflow

1. Inspect existing files under `apps/web` and preserve user changes.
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
| Creating framework internals at repository root | Keep them inside `apps/web` unless this is the only project in the repo. |
| Duplicating shared utilities in app/service code | Move cross-project code to `packages/shared` only when there is a real second consumer. |
| Adding every optional library immediately | Add only libraries justified by requirements or a near-term workflow. |
| Leaving commands undocumented | Update the app/service README and root README command map. |
| Mixing product docs into framework folders | Keep product-level docs in `docs/`. |

## Completion Criteria

- `apps/web` has a coherent internal structure.
- The app/service or engineering area can be validated with documented commands, or limitations are clearly reported.
- Tests have a clear local location and root-level integration point.
- Environment variables are represented in `.env.example` when this area introduces them.
- Choices are aligned with the architecture decision record.
