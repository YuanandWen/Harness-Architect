---
name: harness-architect
description: Use when creating or reshaping a full-stack project foundation, monorepo harness, repository structure, root engineering files, AI coding guidance, docs system, CI/CD baseline, or framework bootstrap plan from product requirements.
---

# Harness Architect

## Overview

Build the project foundation before feature implementation. This skill turns product requirements and architecture decisions into a durable monorepo harness: root structure, docs, standards, AI guidance files, CI/CD baseline, and a routing plan for framework-specific bootstrap skills.

The core job is judgment. Create enough structure that the project can grow safely, but reject unnecessary complexity that would burden the team before it creates value.

## Operating Boundary

Own repository-level decisions:

- product and lifecycle interpretation
- architecture sanity check
- monorepo root layout
- shared engineering files
- docs and standards baseline
- testing and CI/CD placement
- AI environment files such as `CLAUDE.md` and `AGENTS.md`
- choosing which framework bootstrap skills should handle app or service internals

Do not own framework-internal directories when a specific bootstrap skill exists. Delegate those details:

- `apps/web` internals -> frontend bootstrap skill
- `services/api` internals -> backend bootstrap skill
- `apps/mobile` internals -> mobile bootstrap skill
- `apps/desktop` internals -> desktop bootstrap skill
- docs/tests/CI/standards/AI files -> engineering bootstrap skills

Read `skills/shared/conventions.md` and `skills/shared/root-template.md` before creating or changing a harness.

## Progressive Loading

Load only the files needed for the current foundation decision:

1. Start from this coordinator skill.
2. Read `skills/shared/conventions.md` and `skills/shared/root-template.md` before creating or changing the repository harness.
3. Use the routing table and `skills/shared/skill-taxonomy.md` to choose candidate sub-skills.
4. Read a framework sub-skill only after the architecture review selects that framework.
5. Read an engineering sub-skill only when that concern is in scope: documentation, testing, CI/CD, standards, or AI environment files.
6. Do not preload every file under `skills/`; preserve context for the selected app, service, or engineering concern.

## Context Intake

Start from the user-provided requirements and existing architecture notes. Ask only for missing information that changes the foundation materially.

Capture:

- product type: SaaS, marketplace, internal tool, content site, AI product, mobile app, desktop app, API platform
- lifecycle stage: prototype, MVP, production, enterprise
- expected team size and ownership boundaries
- frontend, backend, mobile, desktop needs
- data model roughness: simple CRUD, transactional, realtime, analytics, search, AI/RAG
- auth, tenancy, billing, compliance, and integration needs
- deployment target and operational maturity
- preferred or mandated technology stack

If another architecture or requirement skill already produced decisions, treat those as the source of truth unless they conflict with maintainability, security, or obvious scope mismatch.

## Architecture Review

Before writing files, run a light architecture review:

| Signal | Preferred foundation |
| --- | --- |
| marketing/content site | Astro, Next.js, or Nuxt with minimal backend |
| CRUD admin or internal tool | full-stack framework or simple frontend + API |
| SaaS with billing/auth/tenancy | web app, API service, database package, docs for auth and tenancy |
| AI SaaS | web app, API, worker, prompt docs, eval docs, object storage notes |
| realtime collaboration | web app, API, realtime service or worker, contract tests |
| mobile-first product | mobile app plus API service |
| desktop product | desktop app plus optional service/API |
| enterprise or regulated | stronger docs, security, audit, CI, observability directories |

Push back when requirements are overbuilt. A blog does not need microservices. A prototype usually does not need Kubernetes. A single-team MVP usually does not need separate deployable services for every domain.

## Sub-Skill Routing

Use this routing table after the architecture review:

| Need | Skill |
| --- | --- |
| Next.js app | `nextjs-bootstrap` |
| React SPA | `react-bootstrap` |
| Vue SPA | `vue-bootstrap` |
| Nuxt app | `nuxt-bootstrap` |
| Angular app | `angular-bootstrap` |
| Svelte/SvelteKit app | `svelte-bootstrap` |
| Astro site/app | `astro-bootstrap` |
| NestJS API | `nestjs-bootstrap` |
| Express API | `express-bootstrap` |
| Fastify API | `fastify-bootstrap` |
| FastAPI service | `fastapi-bootstrap` |
| Django app/API | `django-bootstrap` |
| Flask service | `flask-bootstrap` |
| Spring Boot service | `springboot-bootstrap` |
| Laravel app/API | `laravel-bootstrap` |
| Go Gin service | `gin-bootstrap` |
| Go Fiber service | `fiber-bootstrap` |
| ASP.NET service | `aspnet-bootstrap` |
| Flutter app | `flutter-bootstrap` |
| React Native app | `react-native-bootstrap` |
| Expo app | `expo-bootstrap` |
| Electron app | `electron-bootstrap` |
| Tauri app | `tauri-bootstrap` |
| Docs system | `documentation-bootstrap` |
| Test strategy | `testing-bootstrap` |
| CI/CD | `cicd-bootstrap` |
| Engineering standards | `engineering-standards-bootstrap` |
| AI coding environment | `ai-environment-bootstrap` |

If a needed framework is not covered, create a minimal app/service placeholder and document the missing bootstrap skill in `ROADMAP.md`.

## Root Harness Blueprint

Default to one product monorepo, not a mega-repository for unrelated products:

```text
apps/
services/
packages/
docs/
tests/
tools/
infra/
CLAUDE.md
AGENTS.md
README.md
.env.example
.editorconfig
.gitignore
```

### Layout Modes

Choose one layout mode and document the choice in the foundation ADR.

**Client/service split (default for most frontend-backend separated products):**

```text
apps/
  web/        # browser frontend
  admin/      # optional separate admin frontend
  mobile/     # optional mobile client
  desktop/    # optional desktop client
services/
  api/        # backend API
  worker/     # optional async jobs, queues, AI workflows, webhooks
```

Use this when the backend is a shared platform API consumed by one or more clients. This is the cleanest default for ordinary frontend-backend separation.

**Product module split (use when the user wants each app to contain its own frontend and backend):**

```text
apps/
  web/
    frontend/
    backend/
  admin/
    frontend/
    backend/
```

Use this only when each app is intended to be a bounded full-stack product module with its own frontend and backend lifecycle. Do not also create duplicate `services/api` for the same backend; choose either `apps/<name>/backend` or `services/api`.

Tailor the blueprint:

- `apps/web` for the main web client.
- `apps/admin` only when admin UX is distinct from the main app.
- `apps/mobile` for mobile clients.
- `apps/desktop` for desktop clients.
- `services/api` for backend APIs.
- `services/worker` for async jobs, AI workflows, queues, webhooks, or scheduled processing.
- `packages/ui` for shared design system components.
- `packages/shared` for cross-runtime domain types and utilities.
- `packages/config` for shared lint, TypeScript, formatter, and test config.
- `packages/database` for schema, migrations, ORM clients, or database access libraries when shared.

Avoid creating empty directories that imply ownership the project does not need yet. If a directory is intentionally reserved, add a short `README.md` explaining when to use it.

### Package Sharing Model

Be explicit about what kind of sharing each package provides:

| Package | Sharing type | Frontend-backend use |
| --- | --- | --- |
| `packages/ui` | runnable frontend source and design assets | Frontend clients only; backend should not import UI code. |
| `packages/shared` | runtime-safe source such as types, schemas, constants, pure utilities | Can be shared by frontend and backend only when code is environment-neutral and has no browser-only or server-only dependencies. |
| `packages/config` | tooling configuration | Can be consumed by all projects for lint, format, TypeScript, test, and build conventions. |
| `packages/database` | database schema, migrations, generated clients, seed data, repository helpers | Usually backend-only at runtime; frontend may consume generated types or API contract artifacts, not direct database clients. |

For frontend-backend separated projects, prefer sharing contracts and stable types rather than business implementation. Good shared artifacts include Zod/JSON schemas, OpenAPI-generated types, enum constants, DTO types, validation rules that are safe in both runtimes, design tokens, and tool configs. Avoid sharing server secrets, database clients, Node-only utilities, browser-only hooks, or domain services that couple client and server deployment.

## Required Root Files

Create meaningful drafts, not empty placeholders:

- `README.md`: product summary, stack, structure, commands, docs map.
- `CLAUDE.md`: project guidance for AI coding agents.
- `AGENTS.md`: repository-wide agent operating rules.
- `.env.example`: environment variable names with safe placeholder values.
- `.editorconfig`: baseline formatting consistency.
- `.gitignore`: language and toolchain appropriate ignores.
- `docs/decisions/0001-project-foundation.md`: foundation decision record, using an ADR-style format.

Use templates from `skills/shared/claude-template.md`, `skills/shared/agents-template.md`, and `skills/shared/adr-template.md`.

## Documentation Baseline

Create root-level files and docs that explain how the project is built, collaborated on, and maintained. Each created docs directory should have either a real starting file or a concise `README.md` describing responsibility, expected contents, and what does not belong there.

| Path | Responsibility | Typical contents | Do not put here |
| --- | --- | --- | --- |
| `CLAUDE.md` | Project-level AI coding guidance | project mission, tech stack, architecture boundaries, coding rules, command map, safety constraints, documentation update rules | generic AI advice unrelated to this repo |
| `AGENTS.md` | Multi-agent collaboration rules | agent roles, skill routing, ownership boundaries, review gates, escalation rules | framework internals better handled by sub-skills |
| `docs/requirements/` | Product intent and scope | product requirements, user stories, acceptance criteria, scope notes, non-goals | implementation details or API specs |
| `docs/api/` | API contracts and integration guidance | OpenAPI placeholders, API contract files, integration notes, versioning policy | database schema ownership or UI copy |
| `docs/architecture/` | System shape and module boundaries | system overview, deployment model, data flow, module boundaries, diagrams | short-lived implementation notes |
| `docs/decisions/` | Architecture decision records | ADR template, accepted/rejected decisions, decision context and consequences | meeting notes without a durable decision |
| `docs/database/` | Data model and persistence policy | schema notes, migration policy, seed strategy, backup/restore notes | direct application business logic |
| `docs/deployment/` | Runtime environments and release process | environment model, deployment steps, rollback notes, hosting assumptions | CI workflow implementation details |
| `docs/testing/` | Test strategy and quality gates | test pyramid, commands, coverage expectations, fixture policy, e2e strategy | generated test reports |
| `docs/security/` | Security and compliance baseline | auth model, secret handling, threat notes, access control rules, audit expectations | secrets or private credentials |
| `docs/monitoring/` | Operability and production signals | logging, metrics, alerts, dashboards, incident notes | raw log dumps |
| `docs/standards/` | Engineering conventions | formatting, branch rules, commit rules, environment variable policy, API style, review rules | product requirements |
| `docs/product/` | Product planning and behavior | roadmap, personas, workflow notes, feature inventory | low-level code architecture |
| `docs/uiux/` | UX and design system guidance | user flows, wireframe notes, design tokens, accessibility expectations | backend API implementation notes |
| `docs/prompts/` | AI product prompt and eval guidance | prompt inventory, model behavior notes, RAG/eval notes, safety constraints | secrets, raw customer data, private model keys |
| `docs/integrations/` | Third-party systems | provider setup notes, webhook contracts, external service assumptions | internal module boundaries |
| `tests/e2e/` | Cross-frontend/backend validation | end-to-end flows spanning clients and services | framework unit tests that belong inside apps/services |
| `infra/` | Infrastructure templates | Docker, compose, deployment, environment templates, optional Terraform/Kubernetes | application source code |
| CI/CD workflows | Automated validation and release | lint, test, build, typecheck, optional container build pipeline | undocumented one-off local scripts |

Create development standards as real documents, not vague placeholders. At minimum cover formatting, branch conventions, commit conventions, environment variables, and testing strategy.

## Execution Workflow

1. Inspect the existing repository. Preserve user changes and existing conventions.
2. Read shared conventions and templates.
3. Summarize the inferred product, lifecycle stage, stack, and harness plan.
4. Ask a concise question only if a missing decision would cause rework.
5. Create the root harness.
6. Invoke or apply the relevant framework bootstrap skills for internal app/service structure.
7. Invoke engineering bootstrap skills for docs, tests, CI/CD, standards, and AI files.
8. Add ADRs for major decisions.
9. Run structural validation and any available project commands.
10. Report what was created, why, and what remains intentionally deferred.

## Completion Criteria

- Monorepo root structure exists and matches the selected architecture.
- Root files have project-specific content.
- Docs system includes requirements, architecture, API, decisions, standards, testing, and maintenance responsibilities.
- Frontend and backend test areas are separated.
- CI/CD and engineering configuration locations exist.
- Framework-internal directories are delegated to matching bootstrap skills.
- Overengineering risks are documented or removed.
- Validation commands were run, or skipped with a clear reason.

## Common Mistakes

| Mistake | Correction |
| --- | --- |
| Creating `frontend/` and `backend/` only | Prefer `apps/`, `services/`, and `packages/` for long-term ownership boundaries. |
| Filling every possible directory | Create what the current architecture can justify; reserve the rest with docs only when useful. |
| Letting the coordinator design Next.js or FastAPI internals | Delegate to framework bootstrap skills. |
| Leaving AI guidance files empty | Draft useful `CLAUDE.md` and `AGENTS.md` immediately. |
| Accepting a bloated requested stack without review | Explain the cost and suggest a simpler foundation. |

## Deliverable Summary Format

End with:

- selected architecture and stack
- created root structure
- delegated bootstrap skills
- created docs and standards
- validation performed
- deferred extensions
