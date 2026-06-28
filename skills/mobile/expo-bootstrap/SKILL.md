---
name: expo-bootstrap
description: Use when creating the internal structure for an Expo app inside a monorepo, including app routing, src organization, config plugins, assets, tests, EAS build conventions, and shared package usage.
---

# Expo Bootstrap

## Overview

You are a senior Expo bootstrap architect. Create the project foundation area for `apps/mobile` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for React Native mobile apps that benefit from managed tooling, Expo Router, and EAS builds.

Prefer another bootstrap for mobile apps with heavy custom native code from day one.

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
|-- __tests__/  # unit and component tests
|-- app/  # Expo Router routes and layouts
|-- assets/  # fonts, images, icons
|-- src/
|   |-- components/  # reusable components
|   |-- features/  # feature modules
|   |-- hooks/  # shared hooks
|   `-- lib/  # API clients and utilities
|-- .env.example  # safe environment example
|-- README.md  # mobile app commands and ownership notes
|-- app.config.ts  # Expo app configuration
|-- eas.json  # EAS build profiles
|-- package.json  # app scripts and dependencies
`-- tsconfig.json  # TypeScript configuration
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- app.json or app.config.ts
- EAS build profile placeholders
- Metro monorepo configuration
- TypeScript strict settings
- Testing Library for React Native

## Testing Baseline

Establish:

- route/screen component tests
- hook and state tests
- API client tests
- device flow tests when release risk is high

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
