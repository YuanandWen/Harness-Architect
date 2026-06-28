from __future__ import annotations

from pathlib import Path
from textwrap import dedent


ROOT = Path(__file__).resolve().parents[1]


FRONTEND = [
    {
        "path": "skills/frontend/nextjs-bootstrap/SKILL.md",
        "name": "nextjs-bootstrap",
        "description": "Use when creating the internal structure for a Next.js web app inside a monorepo, including App Router layout, server/client boundaries, UI components, tests, middleware, API integration, and Next-specific configuration.",
        "role": "senior Next.js application bootstrap architect",
        "fit": "full-stack React web apps, SaaS dashboards, content-plus-app experiences, auth-heavy applications, and products that benefit from routing, server components, and deployment-oriented conventions.",
        "avoid": "a simple static content site where Astro is enough, or a purely client-rendered widget where React with Vite is simpler.",
        "root": "apps/web",
        "tree": [
            "src/app/ - App Router routes, layouts, loading states, and error boundaries",
            "src/components/ - reusable app components",
            "src/features/ - feature-owned UI, hooks, actions, and tests",
            "src/lib/ - runtime helpers and integration clients",
            "src/server/ - server-only services, auth, data access, and actions",
            "src/hooks/ - shared client hooks",
            "src/middleware.ts - auth, locale, or request middleware when needed",
            "public/ - static assets",
            "tests/e2e/ - Playwright flows for the app",
        ],
        "config": [
            "Next.js config with explicit runtime and image decisions",
            "TypeScript strict configuration",
            "ESLint or Biome aligned with repository standards",
            "Tailwind or existing design system setup when UI is required",
            "Vitest for utilities and client components; Playwright for critical flows",
        ],
        "tests": [
            "route-level smoke tests for critical pages",
            "component tests for reusable UI",
            "server action or route handler tests where business logic lives",
            "Playwright login and primary workflow tests",
        ],
    },
    {
        "path": "skills/frontend/react-bootstrap/SKILL.md",
        "name": "react-bootstrap",
        "description": "Use when creating the internal structure for a React single-page app inside a monorepo, especially Vite-based apps with routes, features, shared components, client state, API clients, tests, and frontend tooling.",
        "role": "senior React SPA bootstrap architect",
        "fit": "client-heavy applications, dashboards, embedded apps, and products that do not need framework-level server rendering.",
        "avoid": "SEO-first sites or apps that need server-rendered routing, where Next.js, Nuxt, or Astro may fit better.",
        "root": "apps/web",
        "tree": [
            "src/app/ - app shell, providers, router setup",
            "src/routes/ - route modules and lazy route boundaries",
            "src/features/ - feature-owned components, hooks, state, and tests",
            "src/components/ - reusable UI components",
            "src/lib/ - API client, formatting, browser utilities",
            "src/stores/ - client state stores when needed",
            "src/hooks/ - shared hooks",
            "public/ - static assets",
            "tests/e2e/ - Playwright flows",
        ],
        "config": [
            "Vite configuration with path aliases",
            "TypeScript strict configuration",
            "ESLint or Biome matching the repo",
            "Vitest and Testing Library",
            "Playwright for end-to-end flows",
        ],
        "tests": [
            "component tests for reusable UI",
            "feature tests around user-visible behavior",
            "API client contract tests when backend contracts exist",
            "Playwright tests for login, navigation, and core workflows",
        ],
    },
    {
        "path": "skills/frontend/vue-bootstrap/SKILL.md",
        "name": "vue-bootstrap",
        "description": "Use when creating the internal structure for a Vue application inside a monorepo, including Vite setup, Composition API conventions, Pinia stores, route modules, tests, and Vue-specific tooling.",
        "role": "senior Vue application bootstrap architect",
        "fit": "Vue SPAs, admin systems, product dashboards, and teams that prefer Single File Components and Composition API.",
        "avoid": "SSR-first Vue products where Nuxt should own the app structure.",
        "root": "apps/web",
        "tree": [
            "src/app/ - app bootstrap and providers",
            "src/router/ - route definitions and guards",
            "src/views/ - route-level views",
            "src/features/ - feature modules",
            "src/components/ - reusable components",
            "src/composables/ - shared Composition API utilities",
            "src/stores/ - Pinia stores",
            "src/lib/ - API clients and utilities",
            "tests/e2e/ - Playwright flows",
        ],
        "config": [
            "Vite Vue configuration",
            "TypeScript strict configuration when TypeScript is selected",
            "Pinia for client state",
            "Vitest and Vue Testing Library",
            "ESLint or Biome aligned with repo standards",
        ],
        "tests": [
            "component tests for SFC behavior",
            "store tests for Pinia business logic",
            "route guard tests where auth or permissions exist",
            "Playwright tests for core flows",
        ],
    },
    {
        "path": "skills/frontend/nuxt-bootstrap/SKILL.md",
        "name": "nuxt-bootstrap",
        "description": "Use when creating the internal structure for a Nuxt application inside a monorepo, including app routes, server routes, composables, plugins, modules, tests, content, and deployment-aware configuration.",
        "role": "senior Nuxt bootstrap architect",
        "fit": "Vue products needing SSR, file-based routing, server routes, content, or deployment-oriented Nuxt conventions.",
        "avoid": "pure Vue SPAs where Nuxt's server and routing conventions add unnecessary weight.",
        "root": "apps/web",
        "tree": [
            "app/ - Nuxt app entry structure when using the modern layout",
            "pages/ - file-based routes when applicable",
            "components/ - auto-imported UI components",
            "composables/ - shared Vue composables",
            "server/api/ - server routes",
            "server/utils/ - server-only helpers",
            "plugins/ - app plugins",
            "middleware/ - route middleware",
            "tests/e2e/ - Playwright flows",
        ],
        "config": [
            "Nuxt configuration with runtime config separation",
            "TypeScript strict settings",
            "ESLint or Biome compatible with Nuxt",
            "Vitest for composables and components",
            "Playwright for SSR and navigation flows",
        ],
        "tests": [
            "component and composable tests",
            "server route tests where logic exists",
            "middleware tests for auth and permissions",
            "Playwright tests for rendered routes",
        ],
    },
    {
        "path": "skills/frontend/angular-bootstrap/SKILL.md",
        "name": "angular-bootstrap",
        "description": "Use when creating the internal structure for an Angular application inside a monorepo, including standalone components, feature modules, services, typed forms, route guards, tests, and Angular tooling.",
        "role": "senior Angular bootstrap architect",
        "fit": "enterprise frontends, form-heavy applications, and teams that benefit from Angular's opinionated architecture.",
        "avoid": "small lightweight interfaces where React, Vue, or Svelte would reduce ceremony.",
        "root": "apps/web",
        "tree": [
            "src/app/core/ - app-wide services, guards, interceptors",
            "src/app/features/ - feature areas with routes and components",
            "src/app/shared/ - reusable components, pipes, and directives",
            "src/app/data-access/ - API clients and query services",
            "src/app/ui/ - presentational components",
            "src/assets/ - static assets",
            "tests/e2e/ - Playwright flows",
        ],
        "config": [
            "Angular workspace configuration",
            "strict TypeScript and template checks",
            "standalone components by default",
            "Vitest/Jest or Angular test runner according to repo standards",
            "Playwright for end-to-end flows",
        ],
        "tests": [
            "component tests for templates and interactions",
            "service tests for business behavior",
            "route guard and interceptor tests",
            "Playwright tests for critical user journeys",
        ],
    },
    {
        "path": "skills/frontend/svelte-bootstrap/SKILL.md",
        "name": "svelte-bootstrap",
        "description": "Use when creating the internal structure for a Svelte or SvelteKit application inside a monorepo, including routes, stores, components, server endpoints, tests, and Svelte-specific tooling.",
        "role": "senior Svelte bootstrap architect",
        "fit": "lean interactive applications, content-plus-app products, and teams that want a compact component model.",
        "avoid": "large enterprise teams that require Angular-style structure, unless SvelteKit is an explicit choice.",
        "root": "apps/web",
        "tree": [
            "src/routes/ - SvelteKit routes and layouts",
            "src/lib/components/ - reusable components",
            "src/lib/features/ - feature-owned UI and logic",
            "src/lib/server/ - server-only logic",
            "src/lib/stores/ - shared stores",
            "src/lib/utils/ - utilities",
            "static/ - static assets",
            "tests/e2e/ - Playwright flows",
        ],
        "config": [
            "SvelteKit or Vite Svelte configuration",
            "TypeScript when selected",
            "ESLint or Biome with Svelte support",
            "Vitest for units and components",
            "Playwright for end-to-end flows",
        ],
        "tests": [
            "component tests for interaction behavior",
            "server endpoint tests when present",
            "store tests for shared behavior",
            "Playwright tests for primary routes",
        ],
    },
    {
        "path": "skills/frontend/astro-bootstrap/SKILL.md",
        "name": "astro-bootstrap",
        "description": "Use when creating the internal structure for an Astro site or content-forward app inside a monorepo, including content collections, islands, components, integrations, tests, and static/SSR deployment choices.",
        "role": "senior Astro bootstrap architect",
        "fit": "marketing sites, docs sites, blogs, content-heavy products, and islands-style interactive pages.",
        "avoid": "deeply stateful SaaS dashboards where Next.js, Nuxt, or a SPA framework is a better primary app.",
        "root": "apps/web",
        "tree": [
            "src/pages/ - file-based routes",
            "src/layouts/ - page layouts",
            "src/components/ - Astro and framework island components",
            "src/content/ - content collections",
            "src/lib/ - content helpers and utilities",
            "public/ - static assets",
            "tests/e2e/ - Playwright flows",
        ],
        "config": [
            "Astro configuration with static or SSR decision",
            "Content collection schemas",
            "TypeScript strict settings",
            "ESLint or Biome aligned with repo standards",
            "Playwright for page and navigation checks",
        ],
        "tests": [
            "content schema validation",
            "page smoke tests",
            "island component tests if using React/Vue/Svelte islands",
            "Playwright tests for critical pages",
        ],
    },
]


BACKEND = [
    {
        "path": "skills/backend/nestjs-bootstrap/SKILL.md",
        "name": "nestjs-bootstrap",
        "description": "Use when creating the internal structure for a NestJS backend service inside a monorepo, including modules, controllers, providers, DTOs, config, database access, tests, and API documentation.",
        "role": "senior NestJS backend bootstrap architect",
        "fit": "TypeScript APIs that benefit from modules, dependency injection, decorators, validation, OpenAPI, and enterprise structure.",
        "avoid": "tiny APIs where Express or Fastify would be clearer.",
        "root": "services/api",
        "tree": [
            "src/main.ts - application bootstrap",
            "src/app.module.ts - root module composition",
            "src/modules/ - domain modules",
            "src/common/ - filters, guards, interceptors, pipes",
            "src/config/ - typed configuration",
            "src/database/ - database module, migrations, repositories",
            "src/auth/ - auth guards and identity plumbing when needed",
            "test/ - integration and e2e tests",
        ],
        "config": [
            "strict TypeScript configuration",
            "validation and serialization conventions",
            "OpenAPI generation when public or frontend-consumed",
            "Jest or Vitest according to repo standard",
            "Dockerfile or service container notes when deployed separately",
        ],
        "tests": [
            "unit tests for providers and domain services",
            "controller or route integration tests",
            "database integration tests around repositories",
            "contract tests for frontend-facing APIs",
        ],
    },
    {
        "path": "skills/backend/express-bootstrap/SKILL.md",
        "name": "express-bootstrap",
        "description": "Use when creating the internal structure for an Express backend service inside a monorepo, including routes, middleware, controllers, services, validation, config, tests, and API documentation.",
        "role": "senior Express backend bootstrap architect",
        "fit": "small to medium Node APIs that need flexibility and minimal framework ceremony.",
        "avoid": "large enterprise APIs that need strong module boundaries, where NestJS may be safer.",
        "root": "services/api",
        "tree": [
            "src/server.ts - HTTP server startup",
            "src/app.ts - Express app assembly",
            "src/routes/ - route registration",
            "src/controllers/ - request handlers",
            "src/services/ - business logic",
            "src/middleware/ - auth, errors, logging, validation",
            "src/config/ - typed config",
            "src/db/ - database access and migrations",
            "tests/ - unit and integration tests",
        ],
        "config": [
            "strict TypeScript when TypeScript is selected",
            "schema validation with a consistent library",
            "central error handling",
            "OpenAPI docs for consumed APIs",
            "Vitest/Jest and Supertest for HTTP tests",
        ],
        "tests": [
            "route integration tests",
            "service unit tests",
            "middleware tests for auth and errors",
            "contract tests for external consumers",
        ],
    },
    {
        "path": "skills/backend/fastify-bootstrap/SKILL.md",
        "name": "fastify-bootstrap",
        "description": "Use when creating the internal structure for a Fastify backend service inside a monorepo, including plugins, routes, schemas, services, typed config, tests, and API documentation.",
        "role": "senior Fastify backend bootstrap architect",
        "fit": "high-performance Node APIs that benefit from schema-first routing and plugin encapsulation.",
        "avoid": "teams unfamiliar with Fastify plugins when Express simplicity matters more.",
        "root": "services/api",
        "tree": [
            "src/server.ts - runtime entry",
            "src/app.ts - Fastify instance assembly",
            "src/plugins/ - encapsulated plugins",
            "src/routes/ - route modules with schemas",
            "src/services/ - business logic",
            "src/schemas/ - shared JSON schemas",
            "src/config/ - typed config",
            "src/db/ - database access",
            "tests/ - unit and integration tests",
        ],
        "config": [
            "strict TypeScript configuration",
            "JSON schema validation and serialization",
            "structured logging",
            "OpenAPI generation from schemas",
            "Vitest/Jest and Fastify inject tests",
        ],
        "tests": [
            "route tests using Fastify injection",
            "schema validation tests",
            "service unit tests",
            "plugin integration tests",
        ],
    },
    {
        "path": "skills/backend/fastapi-bootstrap/SKILL.md",
        "name": "fastapi-bootstrap",
        "description": "Use when creating the internal structure for a FastAPI backend service inside a monorepo, including routers, dependencies, Pydantic schemas, services, database access, tests, and OpenAPI conventions.",
        "role": "senior FastAPI backend bootstrap architect",
        "fit": "Python APIs, AI services, data-adjacent products, async APIs, and services that benefit from Pydantic and automatic OpenAPI.",
        "avoid": "monolithic admin products that Django can deliver faster.",
        "root": "services/api",
        "tree": [
            "app/main.py - application entry",
            "app/api/ - versioned routers",
            "app/core/ - settings, security, logging",
            "app/models/ - ORM models when applicable",
            "app/schemas/ - Pydantic request and response models",
            "app/services/ - business logic",
            "app/repositories/ - database access",
            "app/workers/ - background task entrypoints when needed",
            "tests/ - unit and integration tests",
        ],
        "config": [
            "pyproject.toml with formatter, lint, type, and test tooling",
            "Pydantic settings for environment configuration",
            "Alembic or selected migration tool",
            "OpenAPI tags and versioning",
            "pytest with async support when needed",
        ],
        "tests": [
            "router tests with TestClient or async client",
            "service unit tests",
            "database integration tests with fixtures",
            "OpenAPI schema smoke test",
        ],
    },
    {
        "path": "skills/backend/django-bootstrap/SKILL.md",
        "name": "django-bootstrap",
        "description": "Use when creating the internal structure for a Django backend or full-stack service inside a monorepo, including apps, settings, URLs, models, migrations, admin, tests, and API/docs conventions.",
        "role": "senior Django bootstrap architect",
        "fit": "database-backed products, admin-heavy systems, content workflows, and teams that benefit from Django's batteries-included model.",
        "avoid": "small API-only services where FastAPI or Flask would be lighter.",
        "root": "services/api",
        "tree": [
            "config/ - settings, URLs, ASGI/WSGI",
            "apps/ - domain Django apps",
            "apps/common/ - shared model and utility code",
            "apps/api/ - API routing when separated",
            "templates/ - server-rendered templates when needed",
            "static/ - service-owned static files",
            "tests/ - unit and integration tests",
            "manage.py - Django management entry",
        ],
        "config": [
            "split settings for local, test, and production",
            "Django REST Framework when API-first",
            "migration and seed data conventions",
            "pytest-django or Django test runner",
            "OpenAPI docs when APIs are consumed externally",
        ],
        "tests": [
            "model and manager tests",
            "view/API tests",
            "permission and auth tests",
            "migration smoke checks",
        ],
    },
    {
        "path": "skills/backend/flask-bootstrap/SKILL.md",
        "name": "flask-bootstrap",
        "description": "Use when creating the internal structure for a Flask backend service inside a monorepo, including app factory, blueprints, services, config, database access, tests, and API documentation.",
        "role": "senior Flask backend bootstrap architect",
        "fit": "small Python services, internal APIs, ML-adjacent utilities, and apps that need lightweight explicit structure.",
        "avoid": "large domain-heavy systems where Django or FastAPI gives more built-in structure.",
        "root": "services/api",
        "tree": [
            "app/__init__.py - app factory",
            "app/routes/ - blueprints",
            "app/services/ - business logic",
            "app/models/ - database models",
            "app/extensions.py - extension wiring",
            "app/config.py - typed config pattern",
            "migrations/ - database migrations",
            "tests/ - unit and integration tests",
        ],
        "config": [
            "pyproject.toml with formatter, lint, type, and test tools",
            "app factory pattern",
            "central error handling",
            "OpenAPI documentation when API-facing",
            "pytest fixtures for app and client",
        ],
        "tests": [
            "blueprint integration tests",
            "service unit tests",
            "database fixture tests",
            "config loading tests",
        ],
    },
    {
        "path": "skills/backend/springboot-bootstrap/SKILL.md",
        "name": "springboot-bootstrap",
        "description": "Use when creating the internal structure for a Spring Boot backend service inside a monorepo, including packages, controllers, services, repositories, configuration, tests, and API documentation.",
        "role": "senior Spring Boot bootstrap architect",
        "fit": "enterprise JVM services, transactional APIs, regulated systems, and teams invested in Java/Kotlin and Spring conventions.",
        "avoid": "small prototypes where JVM ceremony would slow learning.",
        "root": "services/api",
        "tree": [
            "src/main/java/.../config/ - application configuration",
            "src/main/java/.../controller/ - HTTP controllers",
            "src/main/java/.../service/ - business services",
            "src/main/java/.../repository/ - persistence adapters",
            "src/main/java/.../domain/ - domain entities and value objects",
            "src/main/resources/ - configuration and migrations",
            "src/test/ - unit and integration tests",
        ],
        "config": [
            "Maven or Gradle aligned with repo preference",
            "profile-specific application configuration",
            "Flyway or Liquibase migrations when relational DB is used",
            "Springdoc OpenAPI when APIs are consumed",
            "JUnit and Testcontainers for integration tests",
        ],
        "tests": [
            "service unit tests",
            "controller slice tests",
            "repository integration tests",
            "contract tests for public APIs",
        ],
    },
    {
        "path": "skills/backend/laravel-bootstrap/SKILL.md",
        "name": "laravel-bootstrap",
        "description": "Use when creating the internal structure for a Laravel backend or full-stack service inside a monorepo, including routes, controllers, models, services, policies, migrations, tests, and API documentation.",
        "role": "senior Laravel bootstrap architect",
        "fit": "PHP products, admin-heavy systems, API backends, and teams that benefit from Laravel's batteries-included workflow.",
        "avoid": "microservices that need a smaller runtime and fewer framework conventions.",
        "root": "services/api",
        "tree": [
            "app/Http/Controllers/ - HTTP controllers",
            "app/Models/ - Eloquent models",
            "app/Services/ - business services",
            "app/Policies/ - authorization policies",
            "routes/ - web and API routes",
            "database/migrations/ - schema migrations",
            "database/factories/ - factories",
            "tests/Feature/ - feature tests",
            "tests/Unit/ - unit tests",
        ],
        "config": [
            "Composer and PHP version constraints",
            "environment configuration",
            "queue and scheduler conventions when needed",
            "Pest or PHPUnit",
            "OpenAPI docs when API-facing",
        ],
        "tests": [
            "feature tests for routes",
            "policy tests for authorization",
            "service unit tests",
            "database factory tests",
        ],
    },
    {
        "path": "skills/backend/gin-bootstrap/SKILL.md",
        "name": "gin-bootstrap",
        "description": "Use when creating the internal structure for a Go Gin backend service inside a monorepo, including cmd entrypoints, internal packages, handlers, middleware, services, repositories, tests, and API docs.",
        "role": "senior Go Gin bootstrap architect",
        "fit": "Go APIs where performance, simple deployment, and explicit package boundaries matter.",
        "avoid": "teams that need a more batteries-included web framework or Python/Java ecosystem integration.",
        "root": "services/api",
        "tree": [
            "cmd/api/ - service entrypoint",
            "internal/config/ - configuration loading",
            "internal/http/ - router and handlers",
            "internal/middleware/ - auth, logging, recovery",
            "internal/domain/ - domain models and interfaces",
            "internal/service/ - business logic",
            "internal/repository/ - persistence adapters",
            "migrations/ - database migrations",
            "tests/ - integration fixtures",
        ],
        "config": [
            "Go module configuration",
            "structured logging",
            "OpenAPI generation when consumed by clients",
            "database migration tool",
            "standard Go tests plus integration tags",
        ],
        "tests": [
            "handler tests with httptest",
            "service unit tests",
            "repository integration tests",
            "contract tests for public endpoints",
        ],
    },
    {
        "path": "skills/backend/fiber-bootstrap/SKILL.md",
        "name": "fiber-bootstrap",
        "description": "Use when creating the internal structure for a Go Fiber backend service inside a monorepo, including cmd entrypoints, handlers, middleware, services, repositories, tests, and API docs.",
        "role": "senior Go Fiber bootstrap architect",
        "fit": "Go APIs that prefer Fiber's Express-like ergonomics and high-throughput routing.",
        "avoid": "teams that require net/http compatibility as the primary constraint.",
        "root": "services/api",
        "tree": [
            "cmd/api/ - service entrypoint",
            "internal/config/ - configuration loading",
            "internal/http/ - app, routes, handlers",
            "internal/middleware/ - auth, logging, recovery",
            "internal/domain/ - domain models and interfaces",
            "internal/service/ - business logic",
            "internal/repository/ - persistence adapters",
            "migrations/ - database migrations",
            "tests/ - integration fixtures",
        ],
        "config": [
            "Go module configuration",
            "structured logging",
            "OpenAPI generation when needed",
            "database migration tool",
            "standard Go tests plus integration tags",
        ],
        "tests": [
            "handler tests",
            "service unit tests",
            "repository integration tests",
            "contract tests for public endpoints",
        ],
    },
    {
        "path": "skills/backend/aspnet-bootstrap/SKILL.md",
        "name": "aspnet-bootstrap",
        "description": "Use when creating the internal structure for an ASP.NET backend service inside a monorepo, including projects, controllers/minimal APIs, services, data access, configuration, tests, and API documentation.",
        "role": "senior ASP.NET backend bootstrap architect",
        "fit": ".NET APIs, enterprise backends, Microsoft ecosystem integrations, and teams using C# and Entity Framework.",
        "avoid": "small prototypes where a lighter runtime is preferred.",
        "root": "services/api",
        "tree": [
            "src/Api/ - HTTP entrypoint and controllers or minimal APIs",
            "src/Application/ - use cases and service interfaces",
            "src/Domain/ - domain entities and value objects",
            "src/Infrastructure/ - persistence and external integrations",
            "src/Contracts/ - API contracts when shared",
            "tests/UnitTests/ - unit tests",
            "tests/IntegrationTests/ - integration tests",
        ],
        "config": [
            ".NET solution and project layout",
            "appsettings per environment",
            "Entity Framework migrations when applicable",
            "Swagger/OpenAPI",
            "xUnit/NUnit and integration test host",
        ],
        "tests": [
            "application service unit tests",
            "API integration tests",
            "repository tests with test database",
            "contract tests for clients",
        ],
    },
]


MOBILE_DESKTOP = [
    {
        "path": "skills/mobile/flutter-bootstrap/SKILL.md",
        "name": "flutter-bootstrap",
        "description": "Use when creating the internal structure for a Flutter app inside a monorepo, including lib organization, features, routing, state, platform folders, tests, assets, and mobile release conventions.",
        "role": "senior Flutter bootstrap architect",
        "fit": "cross-platform mobile apps with shared UI and native platform deployment needs.",
        "avoid": "web-first apps where mobile is only a responsive web surface.",
        "root": "apps/mobile",
        "tree": [
            "lib/main.dart - app entry",
            "lib/app/ - app shell, routing, providers",
            "lib/features/ - feature modules",
            "lib/shared/ - shared widgets and utilities",
            "lib/data/ - API clients, repositories, persistence",
            "assets/ - images, fonts, localization resources",
            "test/ - unit and widget tests",
            "integration_test/ - device-level flows",
        ],
        "config": [
            "pubspec.yaml with assets and package constraints",
            "analysis_options.yaml",
            "routing and state management choice documented",
            "flavor/environment conventions",
            "CI-ready test and build commands",
        ],
        "tests": [
            "widget tests for reusable UI",
            "unit tests for state and repositories",
            "integration tests for critical flows",
            "golden tests only when visual stability matters",
        ],
    },
    {
        "path": "skills/mobile/react-native-bootstrap/SKILL.md",
        "name": "react-native-bootstrap",
        "description": "Use when creating the internal structure for a React Native app inside a monorepo, including src organization, navigation, native folders, shared packages, tests, assets, and mobile release conventions.",
        "role": "senior React Native bootstrap architect",
        "fit": "native mobile apps that need React ecosystem reuse and direct native project access.",
        "avoid": "apps that can stay fully managed in Expo with no native customization.",
        "root": "apps/mobile",
        "tree": [
            "src/app/ - app shell and providers",
            "src/navigation/ - navigation stacks and linking",
            "src/screens/ - route-level screens",
            "src/features/ - feature modules",
            "src/components/ - reusable native components",
            "src/lib/ - API clients and utilities",
            "assets/ - fonts, images, icons",
            "ios/ and android/ - native projects",
            "__tests__/ - unit and component tests",
        ],
        "config": [
            "Metro and TypeScript path configuration",
            "native environment configuration",
            "testing-library/react-native setup",
            "Detox or Maestro when e2e is required",
            "release signing docs placeholders",
        ],
        "tests": [
            "component tests for screens and controls",
            "navigation tests for critical flows",
            "API client tests",
            "device e2e tests for login and primary workflow",
        ],
    },
    {
        "path": "skills/mobile/expo-bootstrap/SKILL.md",
        "name": "expo-bootstrap",
        "description": "Use when creating the internal structure for an Expo app inside a monorepo, including app routing, src organization, config plugins, assets, tests, EAS build conventions, and shared package usage.",
        "role": "senior Expo bootstrap architect",
        "fit": "React Native mobile apps that benefit from managed tooling, Expo Router, and EAS builds.",
        "avoid": "mobile apps with heavy custom native code from day one.",
        "root": "apps/mobile",
        "tree": [
            "app/ - Expo Router routes and layouts",
            "src/features/ - feature modules",
            "src/components/ - reusable components",
            "src/lib/ - API clients and utilities",
            "src/hooks/ - shared hooks",
            "assets/ - fonts, images, icons",
            "__tests__/ - unit and component tests",
        ],
        "config": [
            "app.json or app.config.ts",
            "EAS build profile placeholders",
            "Metro monorepo configuration",
            "TypeScript strict settings",
            "Testing Library for React Native",
        ],
        "tests": [
            "route/screen component tests",
            "hook and state tests",
            "API client tests",
            "device flow tests when release risk is high",
        ],
    },
    {
        "path": "skills/desktop/electron-bootstrap/SKILL.md",
        "name": "electron-bootstrap",
        "description": "Use when creating the internal structure for an Electron desktop app inside a monorepo, including main/preload/renderer boundaries, IPC, packaging, tests, security defaults, and desktop release conventions.",
        "role": "senior Electron bootstrap architect",
        "fit": "desktop apps needing Node integration, rich desktop APIs, and mature cross-platform packaging.",
        "avoid": "small desktop apps where Tauri's smaller runtime and security model fit better.",
        "root": "apps/desktop",
        "tree": [
            "src/main/ - main process",
            "src/preload/ - preload scripts and safe bridges",
            "src/renderer/ - UI app",
            "src/shared/ - types shared across process boundaries",
            "src/ipc/ - IPC channels and contracts",
            "assets/ - desktop assets",
            "tests/ - unit and integration tests",
        ],
        "config": [
            "packaging configuration",
            "context isolation and preload security defaults",
            "typed IPC contracts",
            "renderer test tooling",
            "Playwright or Spectron alternative for desktop flows",
        ],
        "tests": [
            "IPC contract tests",
            "main process service tests",
            "renderer component tests",
            "packaging smoke checks",
        ],
    },
    {
        "path": "skills/desktop/tauri-bootstrap/SKILL.md",
        "name": "tauri-bootstrap",
        "description": "Use when creating the internal structure for a Tauri desktop app inside a monorepo, including frontend boundary, Rust commands, capabilities, config, packaging, tests, and desktop security conventions.",
        "role": "senior Tauri bootstrap architect",
        "fit": "desktop apps that benefit from a small runtime, Rust backend commands, and stricter desktop permissions.",
        "avoid": "desktop apps requiring extensive Node ecosystem access in the main process.",
        "root": "apps/desktop",
        "tree": [
            "src/ - frontend app source",
            "src-tauri/src/ - Rust command and app logic",
            "src-tauri/capabilities/ - permission capabilities",
            "src-tauri/icons/ - desktop icons",
            "src/shared/ - shared TypeScript contracts",
            "tests/ - frontend and integration tests",
        ],
        "config": [
            "tauri.conf configuration",
            "Rust workspace awareness when applicable",
            "typed command contracts",
            "frontend build integration",
            "packaging and signing notes",
        ],
        "tests": [
            "Rust command tests",
            "frontend component tests",
            "command contract tests",
            "packaging smoke checks",
        ],
    },
]


ENGINEERING = [
    {
        "path": "skills/engineering/documentation-bootstrap/SKILL.md",
        "name": "documentation-bootstrap",
        "description": "Use when creating or repairing a project's documentation system, including requirements, architecture, API, database, deployment, testing, security, monitoring, ADR, product, UI/UX, prompt, and integration docs.",
        "role": "senior documentation systems architect",
        "fit": "any project foundation that needs durable docs locations and initial content.",
        "avoid": "one-off notes that do not belong in the repository.",
        "root": "docs",
        "tree": [
            "requirements/ - user stories, acceptance criteria, scope notes",
            "architecture/ - system diagrams and technical overview",
            "api/ - OpenAPI, API guides, contract notes",
            "database/ - schema notes and migration policy",
            "deployment/ - environment and release docs",
            "testing/ - test strategy and commands",
            "security/ - auth, threat model, secrets handling",
            "monitoring/ - logs, metrics, alerts, dashboards",
            "decisions/ - architecture decision records",
            "standards/ - engineering standards",
            "product/ - roadmap, personas, workflows, and feature inventory",
            "uiux/ - user flows, wireframes, design tokens, and accessibility notes",
            "prompts/ - prompt inventory, AI behavior notes, RAG/eval guidance",
            "integrations/ - third-party provider setup and webhook contracts",
        ],
        "config": [
            "README.md in each created docs area",
            "ADR numbering convention",
            "links from root README",
            "ownership notes where teams differ",
            "prompt and AI docs for AI products",
        ],
        "tests": [
            "docs map exists from root README",
            "ADR for foundation decisions exists",
            "API docs location exists for any API",
            "testing docs include commands or placeholders",
        ],
    },
    {
        "path": "skills/engineering/testing-bootstrap/SKILL.md",
        "name": "testing-bootstrap",
        "description": "Use when creating a project's test harness layout, including frontend tests, backend tests, e2e tests, contract tests, fixtures, reports, coverage expectations, and validation commands.",
        "role": "senior test harness architect",
        "fit": "full-stack projects that need test boundaries before feature work begins.",
        "avoid": "projects where tests are fully owned by an existing framework setup and no root coordination is needed.",
        "root": "tests",
        "tree": [
            "e2e/ - cross-app user journeys",
            "contract/ - API and schema contracts",
            "fixtures/ - shared test data",
            "reports/ - generated test reports",
        ],
        "config": [
            "separate frontend and backend test commands",
            "coverage expectations by project type",
            "fixture ownership rules",
            "contract test location for frontend/backend boundary",
            "CI command grouping",
        ],
        "tests": [
            "root test docs explain test layers",
            "frontend and backend commands are separate",
            "e2e test directory exists only when user flows exist",
            "contract tests are planned for consumed APIs",
        ],
    },
    {
        "path": "skills/engineering/cicd-bootstrap/SKILL.md",
        "name": "cicd-bootstrap",
        "description": "Use when creating a project's CI/CD baseline, including lint, typecheck, test, build, security scan, preview deployment, release workflow, environment gates, and monorepo command strategy.",
        "role": "senior CI/CD bootstrap architect",
        "fit": "projects that need automated validation and release structure.",
        "avoid": "throwaway prototypes where local commands are enough and CI would be noise.",
        "root": ".",
        "tree": [
            ".github/workflows/ - GitHub Actions workflows when GitHub is used",
            "infra/ci/ - CI helper scripts and docs",
            "tools/scripts/ - reusable local validation scripts",
            "docs/deployment/ - deployment and environment docs",
            ".env.example - safe environment inventory",
        ],
        "config": [
            "install, lint, typecheck, test, build stages",
            "frontend and backend job separation when useful",
            "cache strategy for package manager and language tooling",
            "secret handling docs",
            "preview and production deployment gates when known",
        ],
        "tests": [
            "CI workflow or documented CI plan exists",
            "local validation command mirrors CI",
            "secrets are not committed",
            "failure paths are visible in workflow names",
        ],
    },
    {
        "path": "skills/engineering/engineering-standards-bootstrap/SKILL.md",
        "name": "engineering-standards-bootstrap",
        "description": "Use when creating repository engineering standards, including naming, Git workflow, commits, branching, API style, errors, logging, security, environment variables, review rules, and documentation policy.",
        "role": "senior engineering standards architect",
        "fit": "projects that need shared rules for humans and AI agents before implementation scales.",
        "avoid": "standards that duplicate an existing company handbook without project-specific adaptation.",
        "root": "docs/standards",
        "tree": [
            "naming.md - naming and file conventions",
            "git-workflow.md - branch, commit, and review rules",
            "api-style.md - API design conventions",
            "errors-logging.md - error and logging policy",
            "environment.md - environment variable policy",
            "security.md - baseline security expectations",
            "testing.md - test naming and layer rules",
        ],
        "config": [
            "root README links to standards",
            "AGENTS.md summarizes rules agents must follow",
            "CLAUDE.md includes command and workflow expectations",
            "standards avoid vague slogans and include concrete examples",
            "rules match the selected stack",
        ],
        "tests": [
            "standards docs exist for selected project concerns",
            "AI guidance files reference standards",
            "API style exists when an API exists",
            "environment policy exists when env vars exist",
        ],
    },
    {
        "path": "skills/engineering/ai-environment-bootstrap/SKILL.md",
        "name": "ai-environment-bootstrap",
        "description": "Use when creating AI coding environment files for a repository, including CLAUDE.md, AGENTS.md, agent role guidance, context rules, command inventory, search rules, safety boundaries, and MCP/tooling notes.",
        "role": "senior AI development environment architect",
        "fit": "repositories that will be maintained by AI coding agents or mixed human-agent teams.",
        "avoid": "generic AI files that do not reflect the actual project structure or commands.",
        "root": ".",
        "tree": [
            "CLAUDE.md - project guidance for Claude-style agents",
            "AGENTS.md - repository-wide agent operating instructions",
            ".agents/ - optional role files when the user wants a multi-agent system",
            ".mcp/ - optional MCP configuration docs or placeholders",
            ".vscode/ - optional editor task recommendations",
            ".cursor/ - optional Cursor-specific guidance when used",
        ],
        "config": [
            "project context and stack summary",
            "commands for install, run, test, lint, build",
            "search and file-editing rules",
            "git workflow and user-change preservation rules",
            "completion criteria and validation expectations",
        ],
        "tests": [
            "CLAUDE.md and AGENTS.md are not empty",
            "commands match actual package/service layout",
            "agent boundaries match monorepo directories",
            "rules do not conflict with user-provided AGENTS.md",
        ],
    },
]


def bullet(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def split_tree_item(item: str) -> tuple[str, str]:
    if " - " not in item:
        return item.strip(), ""
    path, description = item.split(" - ", 1)
    return path.strip(), description.strip()


def build_tree(root: str, items: list[str]) -> str:
    tree: dict[str, dict] = {}
    comments: dict[tuple[str, ...], str] = {}
    directories: set[tuple[str, ...]] = set()

    for item in items:
        path, description = split_tree_item(item)
        explicit_directory = path.endswith("/")
        clean_path = path.strip("/")
        if not clean_path:
            continue
        parts = tuple(part for part in clean_path.split("/") if part)
        node = tree
        for part in parts:
            node = node.setdefault(part, {})
        basename = parts[-1]
        if explicit_directory or "." not in basename:
            directories.add(parts)
        if description:
            comments[parts] = description

    lines = [f"{root.rstrip('/')}/"]

    def sort_key(name: str) -> tuple[int, str]:
        return (0 if "." not in name else 1, name)

    def walk(node: dict[str, dict], prefix: str, ancestors: tuple[str, ...]) -> None:
        names = sorted(node, key=sort_key)
        for index, name in enumerate(names):
            is_last = index == len(names) - 1
            connector = "`-- " if is_last else "|-- "
            child_prefix = "    " if is_last else "|   "
            path = ancestors + (name,)
            child = node[name]
            suffix = "/" if child or path in directories else ""
            comment = f"  # {comments[path]}" if path in comments else ""
            lines.append(f"{prefix}{connector}{name}{suffix}{comment}")
            if child:
                walk(child, prefix + child_prefix, path)

    walk(tree, "", tuple())
    return "\n".join(lines)


TREE_OVERRIDES: dict[str, list[str]] = {
    "fastapi-bootstrap": [
        "app/api/deps.py - shared API dependencies",
        "app/api/v1/endpoints/ - versioned endpoint modules",
        "app/api/v1/router.py - v1 API router composition",
        "app/core/config.py - typed settings",
        "app/core/security.py - auth and security helpers",
        "app/core/db.py - database session and connection setup",
        "app/crud/ - persistence operations",
        "app/models/ - ORM models",
        "app/schemas/ - Pydantic request and response schemas",
        "app/services/ - business services",
        "app/main.py - application entry",
        "app/worker.py - background worker entrypoint when needed",
        "alembic/versions/ - database migration revisions",
        "alembic/env.py - Alembic environment",
        "tests/api/ - API tests",
        "tests/core/ - core settings and security tests",
        "tests/conftest.py - pytest fixtures",
        "alembic.ini - migration configuration",
        "pyproject.toml - Python project and tooling configuration",
        ".env.example - safe environment example",
        "README.md - service commands and ownership notes",
    ],
}


COMMON_TREE_ADDITIONS: dict[str, list[str]] = {
    "nextjs-bootstrap": [
        "next.config.ts - Next.js configuration",
        "package.json - app scripts and dependencies",
        "tsconfig.json - TypeScript configuration",
        ".env.example - safe environment example",
        "README.md - app commands and ownership notes",
    ],
    "react-bootstrap": [
        "src/main.tsx - client entry",
        "src/app/App.tsx - root app component",
        "vite.config.ts - Vite configuration",
        "package.json - app scripts and dependencies",
        "tsconfig.json - TypeScript configuration",
        ".env.example - safe environment example",
        "README.md - app commands and ownership notes",
    ],
    "vue-bootstrap": [
        "src/main.ts - client entry",
        "src/App.vue - root app component",
        "vite.config.ts - Vite configuration",
        "package.json - app scripts and dependencies",
        "tsconfig.json - TypeScript configuration",
        ".env.example - safe environment example",
        "README.md - app commands and ownership notes",
    ],
    "nuxt-bootstrap": [
        "nuxt.config.ts - Nuxt configuration",
        "package.json - app scripts and dependencies",
        "tsconfig.json - TypeScript configuration",
        ".env.example - safe environment example",
        "README.md - app commands and ownership notes",
    ],
    "angular-bootstrap": [
        "angular.json - Angular workspace configuration",
        "package.json - app scripts and dependencies",
        "tsconfig.json - TypeScript configuration",
        ".env.example - safe environment example",
        "README.md - app commands and ownership notes",
    ],
    "svelte-bootstrap": [
        "svelte.config.js - Svelte configuration",
        "vite.config.ts - Vite configuration",
        "package.json - app scripts and dependencies",
        "tsconfig.json - TypeScript configuration",
        ".env.example - safe environment example",
        "README.md - app commands and ownership notes",
    ],
    "astro-bootstrap": [
        "astro.config.mjs - Astro configuration",
        "package.json - app scripts and dependencies",
        "tsconfig.json - TypeScript configuration",
        ".env.example - safe environment example",
        "README.md - app commands and ownership notes",
    ],
    "nestjs-bootstrap": [
        "src/main.ts - application entry",
        "src/app.module.ts - root module",
        "test/e2e/ - service e2e tests",
        "nest-cli.json - Nest CLI configuration",
        "package.json - service scripts and dependencies",
        "tsconfig.json - TypeScript configuration",
        ".env.example - safe environment example",
        "README.md - service commands and ownership notes",
    ],
    "express-bootstrap": [
        "package.json - service scripts and dependencies",
        "tsconfig.json - TypeScript configuration",
        ".env.example - safe environment example",
        "README.md - service commands and ownership notes",
    ],
    "fastify-bootstrap": [
        "package.json - service scripts and dependencies",
        "tsconfig.json - TypeScript configuration",
        ".env.example - safe environment example",
        "README.md - service commands and ownership notes",
    ],
    "django-bootstrap": [
        "requirements/ - dependency files when not using pyproject",
        "pyproject.toml - Python project and tooling configuration when selected",
        ".env.example - safe environment example",
        "README.md - service commands and ownership notes",
    ],
    "flask-bootstrap": [
        "pyproject.toml - Python project and tooling configuration",
        ".env.example - safe environment example",
        "README.md - service commands and ownership notes",
    ],
    "springboot-bootstrap": [
        "pom.xml - Maven build file when Maven is selected",
        "build.gradle - Gradle build file when Gradle is selected",
        ".env.example - safe environment example",
        "README.md - service commands and ownership notes",
    ],
    "laravel-bootstrap": [
        "composer.json - PHP dependencies and scripts",
        ".env.example - safe environment example",
        "README.md - service commands and ownership notes",
    ],
    "gin-bootstrap": [
        "go.mod - Go module definition",
        ".env.example - safe environment example",
        "README.md - service commands and ownership notes",
    ],
    "fiber-bootstrap": [
        "go.mod - Go module definition",
        ".env.example - safe environment example",
        "README.md - service commands and ownership notes",
    ],
    "aspnet-bootstrap": [
        "Service.sln - .NET solution file",
        ".env.example - safe environment example",
        "README.md - service commands and ownership notes",
    ],
    "flutter-bootstrap": [
        "pubspec.yaml - Flutter dependencies and assets",
        "analysis_options.yaml - Dart analyzer configuration",
        ".env.example - safe environment example",
        "README.md - mobile app commands and ownership notes",
    ],
    "react-native-bootstrap": [
        "package.json - app scripts and dependencies",
        "tsconfig.json - TypeScript configuration",
        ".env.example - safe environment example",
        "README.md - mobile app commands and ownership notes",
    ],
    "expo-bootstrap": [
        "package.json - app scripts and dependencies",
        "tsconfig.json - TypeScript configuration",
        "app.config.ts - Expo app configuration",
        "eas.json - EAS build profiles",
        ".env.example - safe environment example",
        "README.md - mobile app commands and ownership notes",
    ],
    "electron-bootstrap": [
        "package.json - app scripts and dependencies",
        "tsconfig.json - TypeScript configuration",
        ".env.example - safe environment example",
        "README.md - desktop app commands and ownership notes",
    ],
    "tauri-bootstrap": [
        "package.json - frontend scripts and dependencies",
        "src-tauri/Cargo.toml - Rust package configuration",
        "src-tauri/tauri.conf.json - Tauri configuration",
        ".env.example - safe environment example",
        "README.md - desktop app commands and ownership notes",
    ],
}


def tree_items_for(item: dict[str, object]) -> list[str]:
    name = str(item["name"])
    if name in TREE_OVERRIDES:
        return TREE_OVERRIDES[name]
    items = list(item["tree"])
    items.extend(COMMON_TREE_ADDITIONS.get(name, []))
    return items


def render_skill(item: dict[str, object]) -> str:
    is_engineering = str(item["path"]).startswith("skills/engineering/")
    root = str(item["root"])
    root_label = "the repository root" if root == "." else f"`{root}`"
    title = str(item["name"]).replace("-", " ").title()

    if is_engineering:
        scope_intro = f"Own this engineering foundation area rooted at {root_label}:"
        scope_items = [
            "repository-level guidance for this concern",
            "baseline files and documentation",
            "validation expectations",
            "integration with app and service bootstrap skills",
            "clear boundaries for future expansion",
        ]
        workflow_step_3 = "Create the minimal useful engineering foundation for this concern."
        root_mistake = "Scattering repository-level engineering guidance inside app or service folders"
        root_correction = f"Keep this concern organized under {root_label} and link it from root guidance files."
        completion_first = f"{root_label} contains the expected baseline for this engineering concern."
    else:
        scope_intro = f"Own the framework-specific structure inside `{root}`:"
        scope_items = [
            "framework folders and source layout",
            "framework configuration",
            "local test setup",
            "framework-specific docs",
            "app/service commands",
            "integration points with shared packages",
        ]
        workflow_step_3 = "Create the minimal runnable framework structure."
        root_mistake = "Creating framework internals at repository root"
        root_correction = f"Keep them inside `{root}` unless this is the only project in the repo."
        completion_first = f"`{root}` has a coherent internal structure."

    return f"""---
name: {item["name"]}
description: {item["description"]}
---

# {title}

## Overview

You are a {item["role"]}. Create the project foundation area for {root_label} after `harness-architect` has selected this bootstrap.

Read `../../shared/conventions.md` before implementation. Follow existing repository conventions when they are stronger than this default.

## Best Fit

Use this bootstrap for {item["fit"]}

Prefer another bootstrap for {item["avoid"]}

## Scope

{scope_intro}

{bullet(scope_items)}

Do not redesign unrelated repository areas. Coordinate root structure through `harness-architect`.

## Directory Structure

Create or align to:

```text
{build_tree(root, tree_items_for(item))}
```

Adjust names to match official framework generators or existing repository conventions when they create an equivalent structure.

## Configuration Baseline

Include or document:

{bullet(item["config"])}

## Testing Baseline

Establish:

{bullet(item["tests"])}

Keep fast unit/component tests near the framework code when that is idiomatic. Put cross-application e2e, contract, fixtures, and reports in the repository-level `tests/` tree.

## Implementation Workflow

1. Inspect existing files under {root_label} and preserve user changes.
2. Confirm this bootstrap still matches the selected architecture.
3. {workflow_step_3}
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
| {root_mistake} | {root_correction} |
| Duplicating shared utilities in app/service code | Move cross-project code to `packages/shared` only when there is a real second consumer. |
| Adding every optional library immediately | Add only libraries justified by requirements or a near-term workflow. |
| Leaving commands undocumented | Update the app/service README and root README command map. |
| Mixing product docs into framework folders | Keep product-level docs in `docs/`. |

## Completion Criteria

- {completion_first}
- The app/service or engineering area can be validated with documented commands, or limitations are clearly reported.
- Tests have a clear local location and root-level integration point.
- Environment variables are represented in `.env.example` when this area introduces them.
- Choices are aligned with the architecture decision record.
"""


def main() -> None:
    for item in FRONTEND + BACKEND + MOBILE_DESKTOP + ENGINEERING:
        path = ROOT / str(item["path"])
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_skill(item), encoding="utf-8")
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
