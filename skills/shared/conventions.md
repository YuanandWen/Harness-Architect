# Shared Engineering Foundation Conventions

These conventions apply to every bootstrap skill in this collection.

## Monorepo Shape

Use one repository for one product or platform. Choose one of these layout modes.

### Client/service split

Use this by default for most frontend-backend separated products:

```text
apps/
  web/
  admin/
  mobile/
services/
  api/
  worker/
  jobs/
packages/
  ui/
  config/
  shared/
  database/
docs/
  requirements/
  architecture/
  api/
  database/
  deployment/
  testing/
  security/
  monitoring/
  decisions/
  standards/
  product/
  uiux/
  prompts/
  integrations/
tests/
  e2e/
  contract/
  fixtures/
  reports/
tools/
  scripts/
  generators/
  migrations/
infra/
  docker/
  ci/
  terraform/
  k8s/
```

### Product module split

Use this when the user explicitly wants each app to contain its own frontend and backend:

```text
apps/
  web/
    frontend/
    backend/
  admin/
    frontend/
    backend/
packages/
docs/
tests/
tools/
infra/
```

Do not create duplicate backend ownership. If `apps/web/backend` owns the API, do not also create `services/api` for the same API.

Create only the top-level areas that match the project. Avoid empty architecture theater, but reserve docs and standards directories early because they reduce future drift.

## Package Sharing

Be explicit about whether a package shares runnable source, generated contracts, tool configuration, or assets.

- `packages/ui`: frontend components, design tokens, frontend-only UI assets.
- `packages/shared`: environment-neutral types, schemas, constants, and pure utilities that can safely run in both frontend and backend.
- `packages/config`: shared lint, formatter, TypeScript, test, and build configuration.
- `packages/database`: database schema, migrations, generated clients, seed data, and backend data-access helpers.

Frontend-backend separated projects can share contracts and pure code. They should not share server secrets, direct database clients in frontend code, browser-only hooks in backend code, or business services that force client and server deployments to move together.

## Root Files

Create or update these files unless the project already has stronger equivalents:

- `README.md`
- `CLAUDE.md`
- `AGENTS.md`
- `.gitignore`
- `.editorconfig`
- `.env.example`
- `docs/requirements/README.md`
- `docs/architecture/README.md`
- `docs/api/README.md`
- `docs/standards/README.md`
- `docs/decisions/0001-project-foundation.md`

## Decision Records

Record meaningful architecture choices in `docs/decisions/`. Use ADR-style records for decisions that future maintainers may question:

- monorepo package manager
- frontend framework
- backend framework
- database and ORM
- deployment target
- testing strategy
- auth and tenancy model

## Naming

- Directories: lowercase kebab-case.
- Package names: scoped names where supported, such as `@app/ui`.
- Environment variables: uppercase snake case.
- Docs: lowercase kebab-case markdown files.
- Test fixtures: describe the domain scenario, not implementation details.

## Harness Quality Bar

A generated foundation is acceptable when a future agent or engineer can answer:

- What is this product?
- Which commands install, run, test, lint, and build it?
- Where do frontend, backend, shared packages, docs, tests, and infrastructure live?
- Which architectural decisions were made, and why?
- Where should new features, tests, API docs, and standards go?
- What should not be added because it would overcomplicate the project?

## Documentation Responsibilities

Every root-level documentation area needs a stated responsibility:

- `CLAUDE.md`: mission, stack, boundaries, commands, coding rules, safety constraints, and documentation update rules.
- `AGENTS.md`: multi-agent roles, skill routing, ownership boundaries, review gates, and escalation rules.
- `docs/requirements/`: product requirements, user stories, acceptance criteria, scope, and non-goals.
- `docs/api/`: OpenAPI or API contract placeholders and integration notes.
- `docs/architecture/`: system overview, deployment model, data flow, and module boundaries.
- `docs/decisions/`: ADR template and architecture decision records.
- `tests/e2e/`: cross-frontend/backend end-to-end tests; keep framework unit tests inside apps/services.
- `infra/`: Docker, compose, deployment, and environment templates.
- CI/CD workflows: lint, test, build, typecheck, and optional container build.
- `docs/standards/`: formatting, branch, commit, environment variable, and testing strategy.

## Anti-Patterns

- Do not create microservices for a simple CRUD or content app without a stated operational need.
- Do not add Kafka, Kubernetes, Redis, workers, or search because they are fashionable.
- Do not leave `CLAUDE.md` and `AGENTS.md` empty; even a concise project-specific draft is better than a placeholder.
- Do not bury docs under framework directories when the docs describe product-level decisions.
- Do not mix generated starter code with unclear custom conventions.
