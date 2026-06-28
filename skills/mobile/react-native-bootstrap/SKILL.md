---
name: react-native-bootstrap
description: Use when creating the internal structure for a React Native app inside a monorepo, including src organization, navigation, native folders, shared packages, tests, assets, and mobile release conventions.
---

# React Native Bootstrap

## Overview

You are a senior React Native bootstrap architect. Create the project foundation area for `apps/mobile` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for native mobile apps that need React ecosystem reuse and direct native project access.

Prefer another bootstrap for apps that can stay fully managed in Expo with no native customization.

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
|-- assets/  # fonts, images, icons
|-- ios/
|   `--  and android/  # native projects
|-- src/
|   |-- app/  # app shell and providers
|   |-- components/  # reusable native components
|   |-- features/  # feature modules
|   |-- lib/  # API clients and utilities
|   |-- navigation/  # navigation stacks and linking
|   `-- screens/  # route-level screens
|-- .env.example  # safe environment example
|-- README.md  # mobile app commands and ownership notes
|-- package.json  # app scripts and dependencies
`-- tsconfig.json  # TypeScript configuration
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- Metro and TypeScript path configuration
- native environment configuration
- testing-library/react-native setup
- Detox or Maestro when e2e is required
- release signing docs placeholders

## Testing Baseline

Establish:

- component tests for screens and controls
- navigation tests for critical flows
- API client tests
- device e2e tests for login and primary workflow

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
