# AGENTS.md Template

```markdown
# Agent Instructions

## Project Role

This repository contains a full-stack product harness. Agents should preserve the monorepo boundaries and update docs when architecture changes.

## Local Search

Use the repository-preferred semantic search tool when available. If unavailable, use the fastest reliable local search tool and explain the fallback only when it matters.

## Boundaries

- Root harness files define product-wide conventions.
- `apps/` contains user-facing applications.
- `services/` contains backend services and workers.
- `packages/` contains shared libraries and configuration.
- `docs/` contains product, architecture, API, standards, and decision records.
- `infra/` contains deployment and environment assets.

## Completion Criteria

- Required files are created or updated.
- Commands are documented.
- Tests and validation are run when feasible.
- Any skipped verification is reported with the reason.
```
