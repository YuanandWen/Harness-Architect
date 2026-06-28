---
name: ai-environment-bootstrap
description: Use when creating AI coding environment files for a repository, including CLAUDE.md, AGENTS.md, agent role guidance, context rules, command inventory, search rules, safety boundaries, and MCP/tooling notes.
---

# Ai Environment Bootstrap

## Overview

You are a senior AI development environment architect. Create the project foundation area for the repository root after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for repositories that will be maintained by AI coding agents or mixed human-agent teams.

Prefer another bootstrap for generic AI files that do not reflect the actual project structure or commands.

## Scope

Own this engineering foundation area rooted at the repository root:

- repository-level guidance for this concern
- baseline files and documentation
- validation expectations
- integration with app and service bootstrap skills
- clear boundaries for future expansion

Do not redesign unrelated repository areas. Coordinate root structure through `harness-architect`.

## Directory Structure

Create or align to:

```text
./
|-- .agents/  # optional role files when the user wants a multi-agent system
|-- .cursor/  # optional Cursor-specific guidance when used
|-- .mcp/  # optional MCP configuration docs or placeholders
|-- .vscode/  # optional editor task recommendations
|-- AGENTS.md  # repository-wide agent operating instructions
`-- CLAUDE.md  # project guidance for Claude-style agents
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

- project context and stack summary
- commands for install, run, test, lint, build
- search and file-editing rules
- git workflow and user-change preservation rules
- completion criteria and validation expectations

## Testing Baseline

Establish:

- CLAUDE.md and AGENTS.md are not empty
- commands match actual package/service layout
- agent boundaries match monorepo directories
- rules do not conflict with user-provided AGENTS.md

Keep fast unit/component tests near the framework code when that is idiomatic. Put cross-application e2e, contract, fixtures, and reports in the repository-level `tests/` tree.

## Implementation Workflow

1. Inspect existing files under the repository root and preserve user changes.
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
| Scattering repository-level engineering guidance inside app or service folders | Keep this concern organized under the repository root and link it from root guidance files. |
| Duplicating shared utilities in app/service code | Move cross-project code to `packages/shared` only when there is a real second consumer. |
| Adding every optional library immediately | Add only libraries justified by requirements or a near-term workflow. |
| Leaving commands undocumented | Update the app/service README and root README command map. |
| Mixing product docs into framework folders | Keep product-level docs in `docs/`. |

## Completion Criteria

- the repository root contains the expected baseline for this engineering concern.
- The app/service or engineering area can be validated with documented commands, or limitations are clearly reported.
- Tests have a clear local location and root-level integration point.
- Environment variables are represented in `.env.example` when this area introduces them.
- Choices are aligned with the architecture decision record.
