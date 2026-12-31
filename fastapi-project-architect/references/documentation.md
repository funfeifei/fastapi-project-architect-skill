# Mandatory documentation lifecycle (WSL + uv)

For every completed feature, bug fix, refactor, dependency/configuration change, API change, or structural change, inspect the actual diff and update relevant docs in the SAME task. Never wait for an explicit documentation request. A task is not complete until docs are checked. Do not invent test results or mark unfinished work complete.

## Project docs convention

- Root `README.md`: purpose, WSL + uv setup, start/test commands, navigation.
- Root `AGENTS.md`: project-level AI instructions; preserve existing user rules when updating.
- `docs/architecture/overview.md`: architecture and component responsibilities.
- `docs/architecture/project-structure.md`: current tree and module ownership, updated whenever paths/modules change.
- `docs/architecture/decisions/ADR-NNNN-*.md`: significant, durable decisions; append new ADR rather than rewriting history.
- `docs/features/<feature>.md`: completed behavior, implementation paths, contracts, config, migrations, tests, limitations.
- `docs/api/overview.md`: endpoints, authentication, versioning, compatibility exceptions; link generated OpenAPI where appropriate.
- `docs/development/setup.md`: WSL prerequisites, `uv sync`, `uv run`, environment variables, dependency changes.
- `docs/development/conventions.md`: code/testing/transaction conventions.
- `docs/changes/CHANGELOG.md`: user-visible changes and important fixes, append under Unreleased.
- `docs/progress/CURRENT_STATUS.md`: verified completed work, open tasks, blockers, tests actually run. Keep current, not an endless daily journal.

For tiny Lite projects, avoid empty documentation: create a minimal README, AGENTS.md, project-structure.md, CHANGELOG.md, CURRENT_STATUS.md; add feature/API/ADR docs when warranted. For Enterprise projects create the full docs layout.

## Agent end-of-task routine
1. Read existing AGENTS.md and docs before coding.
2. Implement requested code in the chosen architecture.
3. Run applicable `uv run pytest`, `uv run ruff check .`, `uv run ruff format --check .`, and other configured checks inside WSL when available.
4. Inspect `git diff --name-status` and untracked files. Map changes to docs:
   - paths/modules moved/added/removed -> project-structure.md;
   - feature behavior -> docs/features/ relevant page;
   - routes/contracts -> docs/api/overview.md;
   - dependencies/env/commands -> setup.md;
   - architecture/technology -> overview.md and ADR if consequential;
   - user-visible changes -> CHANGELOG.md;
   - every completed development task -> CURRENT_STATUS.md.
5. Update documents from verified code, never fabricate endpoints, test results, or completion status. Preserve unrelated sections and prior ADRs.
6. Run `uv run python tools/check_docs.py --base <git-ref>` if installed, or the equivalent bundled checker; treat failures as actionable. For a new uncommitted repo, review manually.
7. In final report list code changes, documentation files updated, tests executed/passed/failed/skipped, and remaining work.

## Automation and limitations
- Use `assets/AGENTS.md` as the seed, adapting it to the actual project and keeping existing project-specific instructions.
- Use `scripts/init_docs.py <project-root> --profile lite|enterprise` to create missing documentation skeletons without overwriting existing files. Copy `scripts/check_docs.py` to project `tools/check_docs.py` when the user requests enforceable checks.
- Git hook/CI can **detect** missing doc changes but cannot generate accurate feature descriptions. Agent owns semantic documentation. Avoid hard-blocking trivial source changes when no relevant docs need updating; allow documented exceptions.
- For GitHub Actions, run the checker against the PR base commit. For pre-commit, use the staged diff base/changed-file set rather than assuming working tree represents the commit.
