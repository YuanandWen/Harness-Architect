# CLAUDE.md Template

```markdown
# Project Guidance

## Product Context

[Describe the product, users, business domain, and current stage.]

## Tech Stack

- Frontend:
- Backend:
- Database:
- Package manager:
- Deployment:

## Commands

- Install:
- Run development:
- Test:
- Lint:
- Build:

## Architecture Rules

- Keep product-level docs in `docs/`.
- Keep reusable code in `packages/`.
- Keep service-owned code inside the owning app or service.
- Record meaningful architecture decisions in `docs/decisions/`.

## Testing Rules

- Add unit tests near code when the framework expects it.
- Add integration, contract, and e2e tests under `tests/`.
- Do not mark work complete until relevant tests pass or the failure is explained.

## Git Workflow

- Work on the current branch unless the user asks for a branch or worktree.
- Do not revert unrelated user changes.
- Keep commits focused and explain validation.
```
