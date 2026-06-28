# Engineering Foundation Skills

Engineering Foundation Skills is an open skill collection for creating production-grade project foundations. It helps AI coding agents turn product requirements and architecture decisions into a maintainable monorepo harness with clear boundaries, documentation, standards, testing, CI/CD, and framework-specific bootstrap guidance.

This project is not just a folder template. It is an architecture-oriented skill system: the root skill decides the foundation shape, then specialized sub-skills define the internal structure for frontend, backend, mobile, desktop, and engineering concerns.

## Why This Exists

Many generated projects start with a few directories and no durable engineering model. After several weeks, nobody knows where API contracts live, which docs are authoritative, how tests are layered, what agents are allowed to change, or whether shared packages are real code sharing or accidental coupling.

This collection aims to make the first scaffold structurally useful:

- clear monorepo ownership boundaries
- explicit frontend/backend layout modes
- root guidance for humans and AI agents
- documentation responsibilities from day one
- framework-specific internal structure handled by focused skills
- shared packages explained by sharing type
- validation scripts and eval prompts for future improvement

## Skill Architecture

The collection is layered.

| Layer | Location | Responsibility |
| --- | --- | --- |
| Harness Architect | `SKILL.md` | Interprets requirements, reviews architecture fit, chooses root layout, creates root docs/files, and routes to sub-skills. |
| Chinese reading copy | `SKILL.zh-CN.md` | Human-readable Chinese version of the coordinator skill. |
| Frontend skills | `skills/frontend/` | Internal structure for Next.js, React, Vue, Nuxt, Angular, Svelte, and Astro apps. |
| Backend skills | `skills/backend/` | Internal structure for NestJS, Express, Fastify, FastAPI, Django, Flask, Spring Boot, Laravel, Gin, Fiber, and ASP.NET services. |
| Mobile skills | `skills/mobile/` | Internal structure for Flutter, React Native, and Expo apps. |
| Desktop skills | `skills/desktop/` | Internal structure for Electron and Tauri apps. |
| Engineering skills | `skills/engineering/` | Documentation, testing, CI/CD, engineering standards, and AI coding environment. |
| Shared references | `skills/shared/` | Common conventions, root templates, AI guidance templates, decision record template, and taxonomy. |

## Loading Model

Load skills progressively instead of reading the whole collection at once:

1. Start with the coordinator `SKILL.md`.
2. Read `skills/shared/conventions.md` and `skills/shared/root-template.md` only when creating or changing the repository harness.
3. Load a framework sub-skill only after the coordinator selects that framework, such as `skills/frontend/nextjs-bootstrap/SKILL.md` for a Next.js app or `skills/backend/fastapi-bootstrap/SKILL.md` for a FastAPI service.
4. Load an engineering sub-skill only when that concern is in scope, such as documentation, testing, CI/CD, engineering standards, or AI environment files.
5. Do not preload every file under `skills/`. The sub-skill descriptions and `skills/shared/skill-taxonomy.md` are enough to decide what to load next.

This keeps the root architect responsible for routing while preserving context budget for the selected app, service, or engineering concern.

## Supported Bootstrap Skills

Frontend:

- `nextjs-bootstrap`
- `react-bootstrap`
- `vue-bootstrap`
- `nuxt-bootstrap`
- `angular-bootstrap`
- `svelte-bootstrap`
- `astro-bootstrap`

Backend:

- `nestjs-bootstrap`
- `express-bootstrap`
- `fastify-bootstrap`
- `fastapi-bootstrap`
- `django-bootstrap`
- `flask-bootstrap`
- `springboot-bootstrap`
- `laravel-bootstrap`
- `gin-bootstrap`
- `fiber-bootstrap`
- `aspnet-bootstrap`

Mobile and desktop:

- `flutter-bootstrap`
- `react-native-bootstrap`
- `expo-bootstrap`
- `electron-bootstrap`
- `tauri-bootstrap`

Engineering:

- `documentation-bootstrap`
- `testing-bootstrap`
- `cicd-bootstrap`
- `engineering-standards-bootstrap`
- `ai-environment-bootstrap`

## Monorepo Layout Modes

The coordinator skill distinguishes two common layout modes.

### Client/Service Split

Recommended for most frontend-backend separated products:

```text
apps/
  web/
  admin/
  mobile/
  desktop/
services/
  api/
  worker/
packages/
docs/
tests/
tools/
infra/
```

Use this when the backend is a shared API consumed by one or more clients.

### Product Module Split

Use this when each app is a bounded full-stack product module:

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

Do not create duplicate backend ownership. Choose either `apps/<name>/backend` or `services/api` for the same backend.

## Root Documentation Responsibilities

The foundation should create root-level files and docs that explain how the project is built, collaborated on, and maintained.

| Path | Responsibility |
| --- | --- |
| `CLAUDE.md` | Project mission, stack, architecture boundaries, coding rules, command map, safety constraints, and docs update rules. |
| `AGENTS.md` | Multi-agent roles, skill routing, ownership boundaries, review gates, and escalation rules. |
| `docs/requirements/` | Product requirements, user stories, acceptance criteria, scope, and non-goals. |
| `docs/api/` | OpenAPI or API contract placeholders and integration guidance. |
| `docs/architecture/` | System overview, deployment model, data flow, and module boundaries. |
| `docs/decisions/` | Decision record template and architecture decision records. |
| `docs/standards/` | Formatting, branch conventions, commit conventions, environment variables, and testing strategy. |
| `tests/e2e/` | Cross-frontend/backend end-to-end tests, not framework unit tests. |
| `infra/` | Docker, compose, deployment, and environment templates. |
| CI/CD workflows | Lint, test, build, typecheck, and optional container build pipelines. |

## Package Sharing Model

Shared packages should describe what type of sharing they provide.

| Package | Sharing type | Frontend/backend usage |
| --- | --- | --- |
| `packages/ui` | Frontend UI source and design assets | Frontend clients only. Backend should not import UI code. |
| `packages/shared` | Runtime-safe types, schemas, constants, and pure utilities | Can be shared by frontend and backend when environment-neutral. |
| `packages/config` | Tooling configuration | Can be consumed by all projects. |
| `packages/database` | Database schema, migrations, generated clients, seed data, backend data helpers | Usually backend-only at runtime; frontend may consume generated types or API contracts. |

For frontend-backend separated projects, prefer sharing contracts and stable types over sharing business implementation.

## Repository Layout

```text
SKILL.md
SKILL.zh-CN.md
README.md
README.zh-CN.md
ROADMAP.md
CHANGELOG.md
evals/
  evals.json
scripts/
  generate_framework_skills.py
  validate_skills.py
skills/
  frontend/
  backend/
  mobile/
  desktop/
  engineering/
  shared/
```

## Validation

Run the structural validator after editing skills:

```powershell
python scripts/validate_skills.py
```

The validator checks:

- root `SKILL.md`
- all nested `SKILL.md` files
- required frontmatter fields
- skill naming consistency
- completion criteria sections
- shared convention references

Expected result:

```text
Validated 29 skill files.
```

## Regenerating Framework Skills

Most framework and engineering sub-skills are generated from structured data in:

```text
scripts/generate_framework_skills.py
```

After editing that source, regenerate and validate:

```powershell
python scripts/generate_framework_skills.py
python scripts/validate_skills.py
```

The root coordinator skill and Chinese reading files are hand-maintained.

## Evaluation Prompts

Evaluation prompts live in:

```text
evals/evals.json
```

They test whether the coordinator skill can:

- create an AI SaaS foundation without missing workers, prompt docs, or decisions
- keep a personal blog/portfolio lean instead of overbuilt
- create an enterprise CRM foundation with Angular, Spring Boot, CI, API docs, database migration docs, testing, standards, and AI guidance

## Contributing

Good contributions improve the skill system without blurring boundaries.

Useful contribution types:

- add a missing framework bootstrap skill
- deepen an existing framework directory blueprint
- improve shared conventions
- add realistic eval prompts
- improve validation coverage
- clarify Chinese and English documentation

Contribution guidelines:

- keep the root skill focused on decisions and root harness design
- keep framework skills focused on internal app/service structure
- avoid duplicating shared conventions across every skill
- run `python scripts/validate_skills.py`
- update both English and Chinese docs when changing user-facing concepts

## License

This project is intended to be open source. Add your chosen license file before publishing.
