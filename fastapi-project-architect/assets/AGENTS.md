# AI Development Instructions

## Environment
- Work inside WSL/Linux; use POSIX commands and Linux paths.
- Prefer source under WSL filesystem (`~/projects/...`) instead of `/mnt/c/...` for better filesystem performance.
- Use `uv` exclusively for project dependency management and Python execution unless explicitly overridden.
- Standard commands: `uv sync`, `uv add <package>`, `uv remove <package>`, `uv run pytest`, `uv run ruff check .`.
- Commit `uv.lock`; never commit `.venv`, `.env`, credentials, or generated secrets.

## Architecture
- Follow `docs/architecture/overview.md` and `docs/architecture/project-structure.md`.
- Preserve existing API contracts and migrations unless asked to change them.

## Mandatory documentation after every development task
1. Inspect actual code and Git diff.
2. Update `docs/architecture/project-structure.md` if structure changed.
3. Update `docs/features/` when feature behavior changed.
4. Update `docs/api/overview.md` when routes/contracts changed.
5. Update `docs/development/setup.md` for dependency, configuration, or command changes.
6. Update `docs/architecture/overview.md` and add ADR for significant architecture decisions.
7. Update `docs/changes/CHANGELOG.md` for meaningful changes.
8. Update `docs/progress/CURRENT_STATUS.md` for completed tasks, verified tests, blockers, and next steps.
9. Run the docs checker when available and report its results.
Do not claim work is complete before required docs are updated. Do not invent successful tests.
