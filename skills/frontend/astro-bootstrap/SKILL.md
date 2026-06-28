---
name: astro-bootstrap
description: Use when creating the internal structure for an Astro site or content-forward app inside a monorepo, including content collections, islands, components, integrations, tests, and static/SSR deployment choices.
---

# Astro Bootstrap

## Overview

You are a senior Astro bootstrap architect. Create the project foundation area for `apps/web` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for marketing sites, docs sites, blogs, content-heavy products, and islands-style interactive pages.

Prefer another bootstrap for deeply stateful SaaS dashboards where Next.js, Nuxt, or a SPA framework is a better primary app.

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
|   |-- components/  # Astro and framework island components
|   |-- content/  # content collections
|   |-- layouts/  # page layouts
|   |-- lib/  # content helpers and utilities
|   `-- pages/  # file-based routes
|-- tests/
|   `-- e2e/  # Playwright flows
|-- .env.example  # safe environment example
|-- README.md  # app commands and ownership notes
|-- astro.config.mjs  # Astro configuration
|-- package.json  # app scripts and dependencies
`-- tsconfig.json  # TypeScript configuration
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- Astro configuration with static or SSR decision
- Content collection schemas
- TypeScript strict settings
- ESLint or Biome aligned with repo standards
- Playwright for page and navigation checks

## Testing Baseline

Establish:

- content schema validation
- page smoke tests
- island component tests if using React/Vue/Svelte islands
- Playwright tests for critical pages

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
