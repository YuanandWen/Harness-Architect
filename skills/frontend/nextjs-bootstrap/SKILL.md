---
name: nextjs-bootstrap
description: Use when creating the internal structure for a Next.js web app inside a monorepo, including App Router layout, server/client boundaries, UI components, tests, middleware, API integration, and Next-specific configuration.
---

# Nextjs Bootstrap

## Overview

You are a senior Next.js application bootstrap architect. Create the project foundation area for `apps/web` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for full-stack React web apps, SaaS dashboards, content-plus-app experiences, auth-heavy applications, and products that benefit from routing, server components, and deployment-oriented conventions.

Prefer another bootstrap for a simple static content site where Astro is enough, or a purely client-rendered widget where React with Vite is simpler.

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
|   |-- app/  # App Router routes, layouts, loading states, and error boundaries
|   |-- components/  # reusable app components
|   |-- features/  # feature-owned UI, hooks, actions, and tests
|   |-- hooks/  # shared client hooks
|   |-- lib/  # runtime helpers and integration clients
|   |-- server/  # server-only services, auth, data access, and actions
|   `-- middleware.ts  # auth, locale, or request middleware when needed
|-- tests/
|   `-- e2e/  # Playwright flows for the app
|-- .env.example  # safe environment example
|-- README.md  # app commands and ownership notes
|-- next.config.ts  # Next.js configuration
|-- package.json  # app scripts and dependencies
`-- tsconfig.json  # TypeScript configuration
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- Next.js config with explicit runtime and image decisions
- TypeScript strict configuration
- ESLint or Biome aligned with repository standards
- Tailwind or existing design system setup when UI is required
- Vitest for utilities and client components; Playwright for critical flows

## Testing Baseline

Establish:

- route-level smoke tests for critical pages
- component tests for reusable UI
- server action or route handler tests where business logic lives
- Playwright login and primary workflow tests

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
