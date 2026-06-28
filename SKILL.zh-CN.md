# Harness Architect 中文版

> 这份文件是根目录 `SKILL.md` 的中文阅读版，方便理解主控 skill 的职责。真正供系统触发和安装使用的仍然是英文 `SKILL.md`。

## 概览

这个主控 skill 用于在功能开发之前搭建项目基础设施。它会把产品需求和架构决策转化成一个可长期演进的 Monorepo harness，包括根目录结构、文档体系、工程规范、AI 编码指导文件、CI/CD 基线，以及调用各个框架子 skill 的路由计划。

它的核心不是“创建很多目录”，而是架构判断：建立足够支撑项目成长的结构，同时拒绝会提前拖累团队的过度设计。

## 职责边界

主控 skill 负责仓库级决策：

- 理解产品类型和生命周期阶段
- 做轻量架构审查
- 设计 Monorepo 根目录
- 创建共享工程文件
- 建立文档和规范基线
- 放置测试与 CI/CD 结构
- 创建 `CLAUDE.md`、`AGENTS.md` 等 AI 环境文件
- 选择哪些框架子 skill 负责 app 或 service 内部结构

主控 skill 不负责具体框架内部目录。已有对应子 skill 时，应委托出去：

- `apps/web` 内部结构交给前端 bootstrap skill
- `services/api` 内部结构交给后端 bootstrap skill
- `apps/mobile` 内部结构交给移动端 bootstrap skill
- `apps/desktop` 内部结构交给桌面端 bootstrap skill
- docs、tests、CI、standards、AI 文件交给工程类 bootstrap skill

在创建或修改 harness 前，先阅读：

- `skills/shared/conventions.md`
- `skills/shared/root-template.md`

## 按需加载

只加载当前 foundation 决策需要的文件：

1. 先从这个主控 skill 开始。
2. 在创建或修改仓库级 harness 前，读取 `skills/shared/conventions.md` 和 `skills/shared/root-template.md`。
3. 用路由表和 `skills/shared/skill-taxonomy.md` 选择候选子 skill。
4. 只有架构评审选中了某个框架后，才读取对应框架子 skill。
5. 只有相关工程事项进入范围时，才读取工程类子 skill：文档、测试、CI/CD、规范或 AI 环境文件。
6. 不要预加载 `skills/` 下的所有文件，把上下文预算留给真正被选中的 app、service 或工程事项。

## 上下文收集

优先使用用户已经提供的需求、架构说明和设计文档。只有缺失信息会明显影响 foundation 设计时，才向用户提问。

需要识别：

- 产品类型：SaaS、Marketplace、内部工具、内容站、AI 产品、移动 App、桌面 App、API 平台等
- 生命周期阶段：Prototype、MVP、Production、Enterprise
- 团队规模和模块归属边界
- 是否需要前端、后端、移动端、桌面端
- 数据复杂度：简单 CRUD、事务型、实时协作、分析、搜索、AI/RAG
- 鉴权、多租户、计费、合规、第三方集成需求
- 部署目标和运维成熟度
- 用户指定或偏好的技术栈

如果另一个架构或需求设计 skill 已经产出决策，默认把它作为事实来源；除非存在明显的维护性、安全性或范围冲突。

## 架构评审

写文件前先做轻量架构评审：

| 信号 | 推荐 foundation |
| --- | --- |
| 营销站、内容站 | Astro、Next.js 或 Nuxt，尽量少后端 |
| CRUD 后台、内部工具 | 全栈框架，或简单前端 + API |
| 带计费/鉴权/多租户的 SaaS | Web app、API service、database package、鉴权和租户文档 |
| AI SaaS | Web app、API、worker、prompt docs、eval docs、对象存储说明 |
| 实时协作 | Web app、API、实时服务或 worker、contract tests |
| 移动优先产品 | Mobile app + API service |
| 桌面端产品 | Desktop app + 可选 service/API |
| 企业级或合规项目 | 更强的 docs、security、audit、CI、observability 目录 |

当需求明显过度设计时，需要主动提醒。比如：

- 博客不需要微服务
- 原型通常不需要 Kubernetes
- 单团队 MVP 通常不需要为每个业务域创建独立可部署服务

## 子 Skill 路由

架构评审后，根据技术栈选择对应子 skill：

| 需求 | Skill |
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
| 文档体系 | `documentation-bootstrap` |
| 测试体系 | `testing-bootstrap` |
| CI/CD | `cicd-bootstrap` |
| 工程规范 | `engineering-standards-bootstrap` |
| AI 编码环境 | `ai-environment-bootstrap` |

如果需要的框架暂时没有覆盖，创建最小 app/service 占位，并在 `ROADMAP.md` 记录缺失的 bootstrap skill。

## 根目录 Harness 蓝图

默认采用“一个产品一个 Monorepo”，不是把很多无关产品塞进一个大仓库。

默认根结构：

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

### 布局模式

先选择一种布局模式，并把选择写进 foundation ADR。

**客户端 / 服务端分离模式（大多数前后端分离项目的默认推荐）：**

```text
apps/
  web/        # 浏览器前端
  admin/      # 可选：独立管理端前端
  mobile/     # 可选：移动端客户端
  desktop/    # 可选：桌面端客户端
services/
  api/        # 后端 API
  worker/     # 可选：异步任务、队列、AI workflow、webhook
```

当后端是一个共享平台 API，被一个或多个客户端消费时，优先使用这个模式。这是普通前后端分离项目最清晰的默认结构。

**产品模块模式（当用户希望每个 app 内部都有自己的 frontend/backend）：**

```text
apps/
  web/
    frontend/
    backend/
  admin/
    frontend/
    backend/
```

只有当每个 app 都是一个边界清晰、拥有独立前后端生命周期的全栈产品模块时，才使用这个模式。不要同时为同一个后端再创建重复的 `services/api`；要么用 `apps/<name>/backend`，要么用 `services/api`。

按项目实际情况裁剪：

- `apps/web`：主 Web 客户端
- `apps/admin`：当管理端和主应用体验明显不同时创建
- `apps/mobile`：移动端客户端
- `apps/desktop`：桌面端客户端
- `services/api`：后端 API
- `services/worker`：异步任务、AI workflow、队列、webhook、定时任务
- `packages/ui`：共享设计系统组件
- `packages/shared`：跨运行时共享类型和工具
- `packages/config`：共享 lint、TypeScript、formatter、test 配置
- `packages/database`：数据库 schema、migrations、ORM client 或数据库访问库

不要为了“看起来完整”创建没有当前价值的空目录。如果目录只是预留，需要加简短 `README.md` 说明什么时候使用它。

### Packages 共享模型

必须明确每个 package 到底共享什么：

| Package | 共享类型 | 前后端是否都能用 |
| --- | --- | --- |
| `packages/ui` | 可运行的前端源码和设计资产 | 只给前端客户端使用；后端不应该 import UI 代码。 |
| `packages/shared` | 运行时安全的源码，例如类型、schema、常量、纯工具函数 | 只有当代码不依赖浏览器或服务端专属能力时，才能被前后端同时使用。 |
| `packages/config` | 工具链配置 | 前端、后端、packages 都可以消费，用于 lint、format、TypeScript、test、build 约定。 |
| `packages/database` | 数据库 schema、migration、生成客户端、seed 数据、repository helper | 运行时通常只给后端用；前端最多消费生成类型或 API contract，不应该直接使用数据库 client。 |

前后端分离项目里，优先共享“契约”和“稳定类型”，而不是共享业务实现。适合共享的内容包括 Zod/JSON schema、OpenAPI 生成类型、枚举常量、DTO 类型、前后端都安全的校验规则、design tokens、工具配置。不要共享服务端密钥、数据库 client、Node-only 工具、浏览器-only hooks，或会把前后端部署耦合在一起的 domain service。

## 必备根文件

创建有意义的初稿，而不是空文件：

- `README.md`：产品摘要、技术栈、目录结构、命令、文档地图
- `CLAUDE.md`：给 AI 编码 agent 的项目指导
- `AGENTS.md`：仓库级 agent 操作规则
- `.env.example`：安全的环境变量示例
- `.editorconfig`：基础格式一致性
- `.gitignore`：匹配语言和工具链的忽略规则
- `docs/decisions/0001-project-foundation.md`：项目 foundation 决策记录，采用 ADR 风格格式

模板位置：

- `skills/shared/claude-template.md`
- `skills/shared/agents-template.md`
- `skills/shared/adr-template.md`

## 文档基线

创建根级文件和文档目录，用来说明项目如何构建、协作和维护。每个已创建的文档目录都应该有真实起始文件，或一个简短 `README.md`，说明职责、应该放什么、不应该放什么。

| 路径 | 职责 | 常见内容 | 不应该放 |
| --- | --- | --- | --- |
| `CLAUDE.md` | 项目级 AI 编码指导 | 项目使命、技术栈、架构边界、编码规则、命令地图、安全约束、文档更新方式 | 与本仓库无关的通用 AI 建议 |
| `AGENTS.md` | 多 Agent 协作规则 | Agent 角色、Skill 路由、所有权边界、评审关卡、升级规则 | 具体框架内部结构细节 |
| `docs/requirements/` | 产品意图和范围 | 产品需求、用户故事、验收标准、范围说明、非目标 | 实现细节或 API 规格 |
| `docs/api/` | API 契约和集成说明 | OpenAPI 占位文件、API 契约、集成说明、版本策略 | 数据库 schema 归属或 UI 文案 |
| `docs/architecture/` | 系统结构和模块边界 | 系统概览、部署模型、数据流、模块边界、架构图 | 短期实现备忘 |
| `docs/decisions/` | 架构决策记录 | ADR 模板、已接受/拒绝的决策、决策背景和后果 | 没有形成长期决策的会议记录 |
| `docs/database/` | 数据模型和持久化策略 | schema 说明、migration 策略、seed 策略、备份恢复说明 | 应用业务逻辑 |
| `docs/deployment/` | 运行环境和发布过程 | 环境模型、部署步骤、回滚说明、托管假设 | CI workflow 具体实现细节 |
| `docs/testing/` | 测试策略和质量关卡 | 测试分层、命令、覆盖率期望、fixture 策略、e2e 策略 | 生成的测试报告 |
| `docs/security/` | 安全和合规基线 | 鉴权模型、密钥处理、威胁说明、访问控制、审计期望 | 密钥或私有凭据 |
| `docs/monitoring/` | 可观测性和生产信号 | 日志、指标、告警、仪表盘、事故说明 | 原始日志堆积 |
| `docs/standards/` | 工程约定 | 格式化、分支约定、提交约定、环境变量策略、API 风格、评审规则 | 产品需求 |
| `docs/product/` | 产品规划和行为 | roadmap、用户画像、流程说明、功能清单 | 底层代码架构 |
| `docs/uiux/` | UX 和设计系统指导 | 用户流程、线框说明、design tokens、可访问性要求 | 后端 API 实现说明 |
| `docs/prompts/` | AI 产品 prompt 和 eval 指导 | prompt 清单、模型行为说明、RAG/eval 说明、安全约束 | 密钥、原始客户数据、私有模型 key |
| `docs/integrations/` | 第三方系统 | provider 配置说明、webhook 契约、外部服务假设 | 内部模块边界 |
| `tests/e2e/` | 跨前后端验证 | 覆盖客户端和服务端的端到端流程 | 应放在 app/service 内部的框架单元测试 |
| `infra/` | 基础设施模板 | Docker、compose、部署、环境模板，可选 Terraform/Kubernetes | 应用源码 |
| CI/CD workflows | 自动化验证和发布 | lint、test、build、typecheck，可选容器构建流水线 | 没有文档说明的一次性本地脚本 |

开发规范要写成真实文档，不要只留空目录。至少覆盖格式化、分支约定、提交约定、环境变量和测试策略。

## 执行流程

1. 检查现有仓库，保留用户已有改动和约定。
2. 阅读共享规范和模板。
3. 总结推断出的产品类型、生命周期、技术栈和 harness 方案。
4. 只有缺失信息会造成返工时，才简短提问。
5. 创建根目录 harness。
6. 调用或应用对应框架 bootstrap skill，创建 app/service 内部结构。
7. 调用工程类 bootstrap skill，创建 docs、tests、CI/CD、standards 和 AI 文件。
8. 为重要决策添加 ADR。
9. 运行结构验证和可用的项目命令。
10. 汇报创建了什么、为什么这样做、哪些内容被有意延后。

## 完成标准

- Monorepo 根结构存在，并匹配选定架构。
- 根文件包含项目相关内容。
- 文档体系包含 requirements、architecture、API、decisions、standards、testing 和维护职责说明。
- 前端和后端测试区域分离。
- CI/CD 和工程配置位置存在。
- 框架内部目录交给对应 bootstrap skill。
- 过度设计风险被记录或移除。
- 已运行验证命令；如果无法运行，需要说明原因。

## 常见错误

| 错误 | 修正 |
| --- | --- |
| 只创建 `frontend/` 和 `backend/` | 优先使用 `apps/`、`services/`、`packages/` 表达长期边界。 |
| 创建所有可能目录 | 只创建当前架构能证明有价值的目录；必要时用文档预留。 |
| 主控 skill 设计 Next.js 或 FastAPI 内部结构 | 委托给对应框架 bootstrap skill。 |
| `CLAUDE.md` 和 `AGENTS.md` 留空 | 立即写出有用的项目级初稿。 |
| 不审查用户要求的臃肿技术栈 | 解释成本，并给出更简单的 foundation 建议。 |

## 最终汇报格式

结束时汇报：

- 选定架构和技术栈
- 创建的根结构
- 委托使用的 bootstrap skills
- 创建的文档和规范
- 执行过的验证
- 有意延后的扩展项
