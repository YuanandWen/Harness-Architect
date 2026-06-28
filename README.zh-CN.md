# Engineering Foundation Skills

Engineering Foundation Skills 是一套用于创建生产级项目基础设施的开源 Skill Collection。它帮助 AI 编码 Agent 将产品需求和架构决策转化为可维护的 Monorepo harness，包括清晰的边界、文档体系、工程规范、测试、CI/CD，以及各技术栈的子 skill 引导。

这个项目不是简单的目录模板，而是一套偏架构的 skill 系统：根目录主控 skill 负责决定项目 foundation 的形状，再由专门的子 skill 定义前端、后端、移动端、桌面端和工程基础设施的内部结构。

## 为什么需要这个项目

很多生成出来的项目只有几个目录，却没有长期可维护的工程模型。几周后，团队就会不清楚 API 契约放哪里、哪些文档是权威来源、测试如何分层、Agent 能改哪些文件、共享包到底是代码共享还是意外耦合。

这个 collection 的目标是在项目第一天就建立有用的结构：

- 清晰的 Monorepo 所有权边界
- 明确的前后端布局模式
- 面向人类和 AI Agent 的根级指导文件
- 从一开始就定义文档职责
- 具体框架内部结构交给专门子 skill
- 明确说明 shared packages 的共享类型
- 提供验证脚本和 eval prompts，便于持续改进

## Skill 架构

| 层级 | 位置 | 职责 |
| --- | --- | --- |
| Harness Architect | `SKILL.md` | 解释需求、评审架构合理性、选择根布局、创建根级文档/文件、路由到子 skill。 |
| 中文阅读版 | `SKILL.zh-CN.md` | 主控 skill 的中文阅读版本。 |
| 前端 skills | `skills/frontend/` | Next.js、React、Vue、Nuxt、Angular、Svelte、Astro 的内部结构。 |
| 后端 skills | `skills/backend/` | NestJS、Express、Fastify、FastAPI、Django、Flask、Spring Boot、Laravel、Gin、Fiber、ASP.NET 的内部结构。 |
| 移动端 skills | `skills/mobile/` | Flutter、React Native、Expo 的内部结构。 |
| 桌面端 skills | `skills/desktop/` | Electron、Tauri 的内部结构。 |
| 工程 skills | `skills/engineering/` | 文档、测试、CI/CD、工程规范和 AI 编码环境。 |
| 共享引用 | `skills/shared/` | 通用约定、根模板、AI 指导模板、决策记录模板和 skill 分类。 |

## 按需加载模型

不要一次性读取整个 collection，应按任务逐步加载：

1. 先读取主控 `SKILL.md`。
2. 只有在创建或修改仓库级 harness 时，才读取 `skills/shared/conventions.md` 和 `skills/shared/root-template.md`。
3. 只有当主控 skill 选中某个框架后，才读取对应子 skill，例如 Next.js 读取 `skills/frontend/nextjs-bootstrap/SKILL.md`，FastAPI 读取 `skills/backend/fastapi-bootstrap/SKILL.md`。
4. 只有相关工程事项进入范围时，才读取工程类子 skill，例如文档、测试、CI/CD、工程规范或 AI 环境文件。
5. 不要预加载 `skills/` 下的所有文件。子 skill 的 description 和 `skills/shared/skill-taxonomy.md` 已足够用于决定下一步加载什么。

这样可以让主控 skill 专注路由判断，同时把上下文预算留给真正被选中的 app、service 或工程事项。

## 已支持的 Bootstrap Skills

前端：

- `nextjs-bootstrap`
- `react-bootstrap`
- `vue-bootstrap`
- `nuxt-bootstrap`
- `angular-bootstrap`
- `svelte-bootstrap`
- `astro-bootstrap`

后端：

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

移动端和桌面端：

- `flutter-bootstrap`
- `react-native-bootstrap`
- `expo-bootstrap`
- `electron-bootstrap`
- `tauri-bootstrap`

工程类：

- `documentation-bootstrap`
- `testing-bootstrap`
- `cicd-bootstrap`
- `engineering-standards-bootstrap`
- `ai-environment-bootstrap`

## Monorepo 布局模式

主控 skill 区分两种常见布局。

### 客户端 / 服务端分离模式

大多数前后端分离产品推荐使用：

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

当后端是一个被一个或多个客户端消费的共享 API 时，使用这个模式。

### 产品模块模式

当每个 app 都是一个边界清晰的全栈产品模块时使用：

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

不要创建重复的后端归属。对于同一个后端，要么使用 `apps/<name>/backend`，要么使用 `services/api`。

## 根级文档职责

项目 foundation 应该创建根级文件和文档，用来说明项目如何构建、协作和维护。

| 路径 | 职责 |
| --- | --- |
| `CLAUDE.md` | 项目使命、技术栈、架构边界、编码规则、命令地图、安全约束和文档更新方式。 |
| `AGENTS.md` | 多 Agent 角色、Skill 路由、所有权边界、评审关卡和升级规则。 |
| `docs/requirements/` | 产品需求、用户故事、验收标准、范围和非目标。 |
| `docs/api/` | OpenAPI 或 API 契约占位文件，以及集成说明。 |
| `docs/architecture/` | 系统概览、部署模型、数据流和模块边界。 |
| `docs/decisions/` | 决策记录模板和架构决策记录。 |
| `docs/standards/` | 格式化、分支约定、提交约定、环境变量和测试策略。 |
| `tests/e2e/` | 跨前后端的端到端测试，不放框架内部单元测试。 |
| `infra/` | Docker、compose、部署和环境模板。 |
| CI/CD workflows | lint、test、build、typecheck，以及可选的容器构建流水线。 |

## Packages 共享模型

共享包必须说明它共享的到底是什么类型。

| Package | 共享类型 | 前后端用法 |
| --- | --- | --- |
| `packages/ui` | 前端 UI 源码和设计资产 | 只给前端客户端使用，后端不应该 import UI 代码。 |
| `packages/shared` | 运行时安全的类型、schema、常量和纯工具函数 | 只有环境中立时，才能被前后端同时使用。 |
| `packages/config` | 工具链配置 | 所有项目都可以消费。 |
| `packages/database` | 数据库 schema、migration、生成客户端、seed 数据、后端数据 helper | 运行时通常只给后端用；前端最多消费生成类型或 API contract。 |

前后端分离项目里，优先共享契约和稳定类型，而不是共享业务实现。

## 仓库结构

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

## 验证

编辑 skill 后运行结构验证：

```powershell
python scripts/validate_skills.py
```

验证脚本会检查：

- 根目录 `SKILL.md`
- 所有嵌套的 `SKILL.md`
- 必需 frontmatter 字段
- skill 命名一致性
- completion criteria 是否存在
- 是否引用共享规范

期望结果：

```text
Validated 29 skill files.
```

## 重新生成框架子 Skill

大多数框架和工程类子 skill 由结构化数据生成，来源文件是：

```text
scripts/generate_framework_skills.py
```

修改后重新生成并验证：

```powershell
python scripts/generate_framework_skills.py
python scripts/validate_skills.py
```

根目录主控 skill 和中文阅读文件是手动维护的。

## Eval Prompts

评估用例位于：

```text
evals/evals.json
```

它们用于测试主控 skill 是否能：

- 创建 AI SaaS foundation，不遗漏 worker、prompt docs 或 decisions
- 让个人博客/作品集保持轻量，而不是过度设计
- 创建企业 CRM foundation，覆盖 Angular、Spring Boot、CI、API 文档、数据库迁移文档、测试、规范和 AI 指导

## 贡献

好的贡献应该增强 skill system，而不是模糊职责边界。

适合贡献的内容：

- 添加缺失的框架 bootstrap skill
- 深化已有框架目录蓝图
- 改进共享规范
- 添加真实的 eval prompts
- 提升验证脚本覆盖
- 优化中英文文档表达

贡献原则：

- 根 skill 专注决策和根 harness 设计
- 框架 skill 专注 app/service 内部结构
- 不要在每个 skill 里重复共享规范
- 运行 `python scripts/validate_skills.py`
- 修改面向用户的概念时，同步更新中英文文档

## License

本项目计划开源发布。发布前请添加你选择的 license 文件。
