---
name: react-bootstrap
description: Use when creating the internal structure for a React single-page app inside a monorepo, especially Vite-based apps with routes, features, shared components, client state, API clients, tests, and frontend tooling.
---

# React Bootstrap

## Overview

You are a senior React SPA bootstrap architect. Create the project foundation area for `apps/web` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for client-heavy applications, dashboards, embedded apps, and products that do not need framework-level server rendering.

Prefer another bootstrap for SEO-first sites or apps that need server-rendered routing, where Next.js, Nuxt, or Astro may fit better.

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
|-- public/  # static assets
|-- src/
|   |-- app/  # app shell, providers, router setup
|   |   `-- App.tsx  # root app component
|   |-- components/  # reusable UI components
|   |-- features/  # feature-owned components, hooks, state, and tests
|   |-- hooks/  # shared hooks
|   |-- lib/  # API client, formatting, browser utilities
|   |-- routes/  # route modules and lazy route boundaries
|   |-- stores/  # client state stores when needed
|   `-- main.tsx  # client entry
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

- Vite configuration with path aliases
- TypeScript strict configuration
- ESLint or Biome matching the repo
- Vitest and Testing Library
- Playwright for end-to-end flows

## Testing Baseline

Establish:

- component tests for reusable UI
- feature tests around user-visible behavior
- API client contract tests when backend contracts exist
- Playwright tests for login, navigation, and core workflows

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
