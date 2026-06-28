---
name: tauri-bootstrap
description: Use when creating the internal structure for a Tauri desktop app inside a monorepo, including frontend boundary, Rust commands, capabilities, config, packaging, tests, and desktop security conventions.
---

# Tauri Bootstrap

## Overview

You are a senior Tauri bootstrap architect. Create the project foundation area for `apps/desktop` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for desktop apps that benefit from a small runtime, Rust backend commands, and stricter desktop permissions.

Prefer another bootstrap for desktop apps requiring extensive Node ecosystem access in the main process.

## Scope

Own the framework-specific structure inside `apps/desktop`:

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
apps/desktop/
|-- src/  # frontend app source
|   `-- shared/  # shared TypeScript contracts
|-- src-tauri/
|   |-- capabilities/  # permission capabilities
|   |-- icons/  # desktop icons
|   |-- src/  # Rust command and app logic
|   |-- Cargo.toml  # Rust package configuration
|   `-- tauri.conf.json  # Tauri configuration
|-- tests/  # frontend and integration tests
|-- .env.example  # safe environment example
|-- README.md  # desktop app commands and ownership notes
`-- package.json  # frontend scripts and dependencies
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- tauri.conf configuration
- Rust workspace awareness when applicable
- typed command contracts
- frontend build integration
- packaging and signing notes

## Testing Baseline

Establish:

- Rust command tests
- frontend component tests
- command contract tests
- packaging smoke checks

Keep fast unit/component tests near the framework code when that is idiomatic. Put cross-application e2e, contract, fixtures, and reports in the repository-level `tests/` tree.

## Implementation Workflow

1. Inspect existing files under `apps/desktop` and preserve user changes.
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
| Creating framework internals at repository root | Keep them inside `apps/desktop` unless this is the only project in the repo. |
| Duplicating shared utilities in app/service code | Move cross-project code to `packages/shared` only when there is a real second consumer. |
| Adding every optional library immediately | Add only libraries justified by requirements or a near-term workflow. |
| Leaving commands undocumented | Update the app/service README and root README command map. |
| Mixing product docs into framework folders | Keep product-level docs in `docs/`. |

## Completion Criteria

- `apps/desktop` has a coherent internal structure.
- The app/service or engineering area can be validated with documented commands, or limitations are clearly reported.
- Tests have a clear local location and root-level integration point.
- Environment variables are represented in `.env.example` when this area introduces them.
- Choices are aligned with the architecture decision record.
