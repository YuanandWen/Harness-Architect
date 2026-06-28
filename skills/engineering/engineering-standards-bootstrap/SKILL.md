---
name: engineering-standards-bootstrap
description: Use when creating repository engineering standards, including naming, Git workflow, commits, branching, API style, errors, logging, security, environment variables, review rules, and documentation policy.
---

# Engineering Standards Bootstrap

## Overview

You are a senior engineering standards architect. Create the project foundation area for `docs/standards` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for projects that need shared rules for humans and AI agents before implementation scales.

Prefer another bootstrap for standards that duplicate an existing company handbook without project-specific adaptation.

## Scope

Own this engineering foundation area rooted at `docs/standards`:

- repository-level guidance for this concern
- baseline files and documentation
- validation expectations
- integration with app and service bootstrap skills
- clear boundaries for future expansion

Do not redesign unrelated repository areas. Coordinate root structure through `harness-architect`.

## Directory Structure

Create or align to:

```text
docs/standards/
|-- api-style.md  # API design conventions
|-- environment.md  # environment variable policy
|-- errors-logging.md  # error and logging policy
|-- git-workflow.md  # branch, commit, and review rules
|-- naming.md  # naming and file conventions
|-- security.md  # baseline security expectations
`-- testing.md  # test naming and layer rules
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- root README links to standards
- AGENTS.md summarizes rules agents must follow
- CLAUDE.md includes command and workflow expectations
- standards avoid vague slogans and include concrete examples
- rules match the selected stack

## Testing Baseline

Establish:

- standards docs exist for selected project concerns
- AI guidance files reference standards
- API style exists when an API exists
- environment policy exists when env vars exist

Keep fast unit/component tests near the framework code when that is idiomatic. Put cross-application e2e, contract, fixtures, and reports in the repository-level `tests/` tree.

## Implementation Workflow

1. Inspect existing files under `docs/standards` and preserve user changes.
2. Confirm this bootstrap still matches the selected architecture.
3. Create the minimal useful engineering foundation for this concern.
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
| Scattering repository-level engineering guidance inside app or service folders | Keep this concern organized under `docs/standards` and link it from root guidance files. |
| Duplicating shared utilities in app/service code | Move cross-project code to `packages/shared` only when there is a real second consumer. |
| Adding every optional library immediately | Add only libraries justified by requirements or a near-term workflow. |
| Leaving commands undocumented | Update the app/service README and root README command map. |
| Mixing product docs into framework folders | Keep product-level docs in `docs/`. |

## Completion Criteria

- `docs/standards` contains the expected baseline for this engineering concern.
- The app/service or engineering area can be validated with documented commands, or limitations are clearly reported.
- Tests have a clear local location and root-level integration point.
- Environment variables are represented in `.env.example` when this area introduces them.
- Choices are aligned with the architecture decision record.
