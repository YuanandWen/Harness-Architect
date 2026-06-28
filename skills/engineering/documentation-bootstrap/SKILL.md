---
name: documentation-bootstrap
description: Use when creating or repairing a project's documentation system, including requirements, architecture, API, database, deployment, testing, security, monitoring, ADR, product, UI/UX, prompt, and integration docs.
---

# Documentation Bootstrap

## Overview

You are a senior documentation systems architect. Create the project foundation area for `docs` after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for any project foundation that needs durable docs locations and initial content.

Prefer another bootstrap for one-off notes that do not belong in the repository.

## Scope

Own this engineering foundation area rooted at `docs`:

- repository-level guidance for this concern
- baseline files and documentation
- validation expectations
- integration with app and service bootstrap skills
- clear boundaries for future expansion

Do not redesign unrelated repository areas. Coordinate root structure through `harness-architect`.

## Directory Structure

Create or align to:

```text
docs/
|-- api/  # OpenAPI, API guides, contract notes
|-- architecture/  # system diagrams and technical overview
|-- database/  # schema notes and migration policy
|-- decisions/  # architecture decision records
|-- deployment/  # environment and release docs
|-- integrations/  # third-party provider setup and webhook contracts
|-- monitoring/  # logs, metrics, alerts, dashboards
|-- product/  # roadmap, personas, workflows, and feature inventory
|-- prompts/  # prompt inventory, AI behavior notes, RAG/eval guidance
|-- requirements/  # user stories, acceptance criteria, scope notes
|-- security/  # auth, threat model, secrets handling
|-- standards/  # engineering standards
|-- testing/  # test strategy and commands
`-- uiux/  # user flows, wireframes, design tokens, and accessibility notes
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- README.md in each created docs area
- ADR numbering convention
- links from root README
- ownership notes where teams differ
- prompt and AI docs for AI products

## Testing Baseline

Establish:

- docs map exists from root README
- ADR for foundation decisions exists
- API docs location exists for any API
- testing docs include commands or placeholders

Keep fast unit/component tests near the framework code when that is idiomatic. Put cross-application e2e, contract, fixtures, and reports in the repository-level `tests/` tree.

## Implementation Workflow

1. Inspect existing files under `docs` and preserve user changes.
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
| Scattering repository-level engineering guidance inside app or service folders | Keep this concern organized under `docs` and link it from root guidance files. |
| Duplicating shared utilities in app/service code | Move cross-project code to `packages/shared` only when there is a real second consumer. |
| Adding every optional library immediately | Add only libraries justified by requirements or a near-term workflow. |
| Leaving commands undocumented | Update the app/service README and root README command map. |
| Mixing product docs into framework folders | Keep product-level docs in `docs/`. |

## Completion Criteria

- `docs` contains the expected baseline for this engineering concern.
- The app/service or engineering area can be validated with documented commands, or limitations are clearly reported.
- Tests have a clear local location and root-level integration point.
- Environment variables are represented in `.env.example` when this area introduces them.
- Choices are aligned with the architecture decision record.
