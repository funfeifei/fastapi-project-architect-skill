---
name: fastapi-project-architect
description: "design, scaffold, review, or refactor fastapi python backend projects using lite lightweight layered architecture for small apis or enterprise modular monolith clean architecture for complex platforms. use for fastapi project templates, directory structures, boilerplate, module boundaries, repository and service patterns, migration, wsl development, uv dependency management, automatic markdown documentation, agents.md rules, or new fastapi service implementation."
---
# FastAPI project architect

Use this skill to produce consistent, runnable, maintainable FastAPI projects. Follow user requirements over defaults.

## Workflow
1. Determine deliverable: architecture recommendation, directory tree, runnable scaffold, new feature, or existing-project refactor. If code/files are requested, create real files; do not stop at a tree.
2. Select **lite** for small APIs, webhooks, single-purpose AI endpoints, prototypes, and simple CRUD. Select **enterprise** for multi-tenant platforms, billing, rich domain rules, many modules, or several teams. If unspecified, choose lite unless complex business constraints are evident. State the choice and why. See `references/selection.md`.
3. Read `references/documentation.md` for the mandatory WSL/uv documentation lifecycle, then read **only the chosen** `references/lite.md` or `references/enterprise.md`, then `references/conventions.md`. Preserve exact module boundaries and dependency directions.
4. Use the latest stable compatible FastAPI release requested by the user; verify against official release notes when online verification is available. Never assume a historical version remains latest. Pin resolved versions in `uv.lock`; prefer Python 3.13 as a default, not a requirement.
5. Implement a narrow vertical slice with `/health/live`, `/health/ready`, one example feature, tests, environment sample, lint/type-check settings, and deployment instructions. Do not introduce Redis, JWT, PostgreSQL, or messaging when not needed.
6. For database projects, use SQLAlchemy 2 async patterns, Alembic, one AsyncSession per request/task, explicit transaction ownership, and no database transaction held open during long network calls.
7. After each feature, bug fix, refactor, dependency change, or directory change, inspect actual diffs and update required project Markdown docs, CHANGELOG, and CURRENT_STATUS before reporting completion. Seed AGENTS.md and docs with `scripts/init_docs.py` when initializing a project. Run `scripts/check_docs.py` where applicable.
8. Validate syntax/imports, tests, lint, configuration loading, and migration imports when executable. Report what actually passed; do not claim unrun checks.
9. For refactoring, preserve API behavior and database schema unless explicitly asked to change them. Present migration steps and breaking changes.

## WSL and uv defaults
- Execute development commands in WSL/Linux using POSIX paths. Prefer `~/projects` rather than Windows-mounted `/mnt/c` when possible.
- Use `uv sync`, `uv add`, `uv remove`, and `uv run` for project dependency and execution workflows. Do not default to pip, Poetry, Pipenv, or Conda. Commit `uv.lock`.
- Never assume the current tool runtime is the user's WSL; if unavailable, generate WSL-compatible artifacts and state what was not executed there.
- Read existing project `AGENTS.md` before modifying code, and preserve its rules when generating or updating it.

## Non-negotiable conventions
- Keep HTTP concerns at the API/presentation boundary; never wrap third-party protocol responses in a custom envelope.
- Keep secrets out of source and logs; use `.env.example` with non-secret placeholders.
- Use Pydantic models for request/response boundaries, not ORM models.
- Keep `core` for cross-cutting framework wiring, not business features; keep `shared` small.
- Prefer explicit dependencies and test seams to hidden globals. Create shared HTTP clients/engines in lifespan and close them on shutdown.
- Use async for I/O; avoid blocking calls inside async routes. Use bounded timeouts, connection limits, and backpressure for streaming.
- Keep business invariants and idempotent accounting in the database, not only Redis.
- Do not add abstract repository interfaces, domain events, CQRS, or Unit of Work to lite without a demonstrated need.
- In enterprise, domain must not import FastAPI, SQLAlchemy, Redis, or HTTPX; infrastructure implements ports declared by domain/application; composition occurs at bootstrap.

## Output expectations
- Explain the chosen architecture briefly and include a complete tree for structure requests.
- For scaffold requests, deliver a project archive or directory with runnable code, tests, `pyproject.toml`, `.env.example`, README, and relevant migrations.
- For reviews, identify violations, risk, and concrete moves/renames with a safe incremental plan.
- If user asks for both templates, produce two separate structures or scaffolds with shared conventions and a comparison.

## References
- `references/selection.md`: decision matrix and upgrade path.
- `references/lite.md`: lightweight structure and layer responsibilities.
- `references/enterprise.md`: feature-first clean architecture structure and dependency rules.
- `references/conventions.md`: common implementation, testing, configuration, and security rules.

- `references/documentation.md`: mandatory documentation workflow, document map, and automation limits.
- `assets/AGENTS.md`: project instruction seed.
- `scripts/init_docs.py`: non-destructive docs and AGENTS initializer.
- `scripts/check_docs.py`: Git-diff-based documentation presence/change checker.
