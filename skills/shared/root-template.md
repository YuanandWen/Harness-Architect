# Root Harness Template

Use this as a starting point when creating the repository-level harness. Choose one layout mode.

## Client/Service Split

```text
.
├── apps/
│   ├── web/
│   └── admin/
├── services/
│   ├── api/
│   └── worker/
├── packages/
│   ├── shared/
│   ├── config/
│   └── ui/
├── docs/
│   ├── requirements/
│   ├── architecture/
│   ├── api/
│   ├── database/
│   ├── deployment/
│   ├── testing/
│   ├── security/
│   ├── monitoring/
│   ├── decisions/
│   ├── standards/
│   ├── product/
│   ├── uiux/
│   ├── prompts/
│   └── integrations/
├── tests/
│   ├── e2e/
│   ├── contract/
│   ├── fixtures/
│   └── reports/
├── tools/
│   ├── scripts/
│   └── generators/
├── infra/
│   ├── docker/
│   ├── ci/
│   ├── terraform/
│   └── k8s/
├── CLAUDE.md
├── AGENTS.md
├── README.md
├── .env.example
├── .editorconfig
└── .gitignore
```

## Product Module Split

```text
.
├── apps/
│   ├── web/
│   │   ├── frontend/
│   │   └── backend/
│   └── admin/
│       ├── frontend/
│       └── backend/
├── packages/
│   ├── shared/
│   ├── config/
│   └── ui/
├── docs/
├── tests/
├── tools/
├── infra/
├── CLAUDE.md
├── AGENTS.md
├── README.md
├── .env.example
├── .editorconfig
└── .gitignore
```

Remove unused app or infrastructure directories when the requirements do not justify them. Do not create both `apps/<name>/backend` and `services/api` for the same backend ownership boundary.
