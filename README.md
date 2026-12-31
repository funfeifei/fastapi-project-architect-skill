# fastapi-project-architect

一个面向 AI 编程助手（CodeBuddy / WorkBuddy）的 **FastAPI 项目架构技能包（Skill）**。它把一套经过沉淀的工程规范固化下来，让 AI 在设计、脚手架生成、评审和重构 FastAPI 后端项目时，产出**一致、可运行、可维护**的代码。

它不是需要部署的服务，而是给 AI 用的「知识 + 规范 + 脚本」集合：AI 加载后，会按照既定工作流和模板，帮你搭建符合最佳实践的 Python 后端项目。

## 它能做什么

- **架构推荐**：根据项目规模与复杂度，在「Lite 轻量分层」和「Enterprise 企业级模块化单体 + 清洁架构」两套模板之间选型，并说明理由。
- **脚手架生成**：产出可运行的 FastAPI 项目（含 `pyproject.toml`、`uv.lock`、`.env.example`、测试、健康检查、示例功能、部署说明），而不是只给一张目录树。
- **代码评审**：识别架构违规、风险和具体可落地的移动/重命名方案，给出安全的增量改造计划。
- **既有项目重构**：在不破坏 API 契约和数据库 schema 的前提下，把项目迁移到目标架构。
- **文档自动化**：在每次开发任务后，强制同步更新项目 Markdown 文档、`CHANGELOG`、`CURRENT_STATUS`，并可用脚本做存在性检查。

## 两套架构

| 维度 | Lite 轻量分层 | Enterprise 企业级 |
|---|---|---|
| 适用场景 | Webhook、小型 REST、OCR/TTS 封装、简单 CRUD、原型 | AI 网关、SaaS、RAG 平台、计费、多租户 |
| 团队规模 | 通常 1–3 人 | 多人 / 多团队 |
| 领域复杂度 | 简单规则与事务 | 复杂不变量、工作流、多聚合 |
| 目录结构 | 全局 `api` / `services` / `repositories` | 按功能模块分层（presentation / application / domain / infrastructure） |
| 仓储抽象 | 可选具体类 | 端口/接口（必要时） |
| UoW / 事件 | 默认不引入 | 多仓储事务与集成时可选 |

> 不确定选哪个时，默认选 **Lite**，除非存在明显的复杂业务约束。需要升级时，按功能逐个迁移，避免大爆炸式重写。详见 `references/selection.md`。

## 目录结构

```text
fastapi-project-architect/
├── SKILL.md                       # 技能入口：工作流、默认约定、输出要求
├── assets/
│   └── AGENTS.md                  # 项目级 AI 指令的种子文件
├── references/
│   ├── selection.md               # Lite / Enterprise 选型矩阵与升级路径
│   ├── lite.md                    # 轻量分层架构模板与层职责
│   ├── enterprise.md              # 企业级清洁架构模板与依赖规则
│   ├── conventions.md             # 通用工程规范（uv、SQLAlchemy 2、测试等）
│   └── documentation.md           # 强制文档生命周期与自动化边界
├── scripts/
│   ├── init_docs.py               # 非破坏性地初始化项目文档骨架 + AGENTS.md
│   └── check_docs.py              # 基于 Git diff 的文档存在/变更检查
├── agents/
│   └── ui_metadata.yaml           # Skill 在界面上的展示元数据
└── LICENSE                        # MIT 许可证
```

## 如何安装与使用

本技能包安装到 AI 助手的技能目录后即可使用（通常位于 `~/.codebuddy/skills/` 下）。

### 安装

1. 将本目录放到 AI 助手的技能目录，例如：

   ```bash
   # 假设 AI 助手技能目录为 ~/.codebuddy/skills
   cp -r fastapi-project-architect ~/.codebuddy/skills/
   ```

2. 重启或刷新 AI 助手，让技能被识别加载。

### 使用

安装后，直接向 AI 提出自然语言需求即可触发，例如：

- 「用 FastAPI 帮我搭一个小型 OCR 接口项目」→ 按 Lite 架构生成脚手架。
- 「帮我把现有项目评审一下，看看架构是否合理」→ 输出违规点、风险与增量改造方案。
- 「设计一个多租户 SaaS 后端」→ 按 Enterprise 架构生成模块化单体结构。
- 「把现有项目重构到 enterprise 架构，但不要改 API」→ 增量迁移，保持契约与 schema 稳定。

AI 会遵循 `SKILL.md` 的工作流：先确定交付物 → 选型（Lite/Enterprise）→ 读取对应规范 → 生成/评审/重构 → 同步更新文档，并如实汇报已验证的检查结果。

### 脚本说明（供 AI 或你手动调用）

初始化一个目标项目的文档骨架（非破坏性，已存在的文件不覆盖）：

```bash
python scripts/init_docs.py <项目根目录> --profile lite|enterprise
```

基于 Git diff 检查「改了代码是否同步改了对应文档」：

```bash
python scripts/check_docs.py --root <项目根目录>            # 检查工作区改动
python scripts/check_docs.py --root <项目根目录> --base <ref> --strict   # CI/PR 对比
```

> `check_docs.py` 是启发式检查，只验证文档「是否存在/是否变更」，无法证明语义准确性；真正的文档内容由 AI 依据实际代码生成。

## 核心工程约定

- **开发环境**：WSL/Linux 下开发，使用 POSIX 路径；优先 `~/projects` 而非 `/mnt/c`。
- **依赖管理**：统一使用 `uv`（`uv sync` / `uv add` / `uv remove` / `uv run`），提交 `uv.lock`，不用 pip/Poetry/Pipenv/Conda。
- **技术栈**：Pydantic v2、SQLAlchemy 2 async、Alembic、pytest、pytest-asyncio、HTTPX、Ruff、Pyright。
- **分层纪律**：HTTP 关注点留在 API 层；请求/响应用 Pydantic DTO 而非 ORM 模型；`core` 只做框架横切，不放业务；`shared` 保持精简。
- **安全与健壮**：密钥不进源码和日志，用 `.env.example` 占位；IO 用 async，避免阻塞；限流、超时、背压；业务不变量与幂等记账落在数据库，而非只靠 Redis。
- **企业级硬约束**：domain 不得 import FastAPI / SQLAlchemy / Redis / HTTPX；infrastructure 实现 domain 声明的端口；依赖在 bootstrap 组装。
- **最小化原则**：不需要 Redis/JWT/PostgreSQL/消息队列时就不引入；Lite 不加仓储接口、领域事件、CQRS、UoW 等抽象。

## 许可证

[MIT](./LICENSE) © 2026 linfei
