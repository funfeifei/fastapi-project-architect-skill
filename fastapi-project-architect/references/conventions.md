# Shared engineering conventions

- Use `uv`, `pyproject.toml`, lockfile, Ruff, Pyright, pytest, pytest-asyncio, HTTPX test client, and Alembic when persistence is enabled.
- Keep app creation in `create_app()` or a similarly testable factory. Use lifespan for HTTPX clients, DB engine and Redis; close all on shutdown.
- Use `pydantic-settings` for typed configuration; validate required production secrets on startup. Provide `.env.example`, never `.env` secrets.
- Prefer `Annotated[T, Depends(...)]` at HTTP boundaries. Do not scatter FastAPI Depends inside domain/application code.
- Use SQLAlchemy 2 async engine/sessionmaker; one session per request or background job. Explicit transaction scope. Avoid implicit lazy loading in async code.
- Use typed Pydantic DTOs, `response_model`, explicit error statuses, and pagination for list endpoints. Do not wrap OpenAI-compatible API output.
- Add correlation/request IDs, structured JSON logs, sensitive-data redaction, health live/ready checks, and bounded HTTPX timeout/connection limits.
- Protect admin docs in production; use JWT/RBAC only when authentication is required, and hash API keys instead of storing them as plaintext.
- Test business logic separately from transport, use isolated test DB for persistence, and test auth failures, cancellation, and rollback. CI should run `ruff check`, `ruff format --check`, type checks, tests, migration validation, and Docker build when applicable.
- When generating a runnable scaffold, verify imports, package layout, startup, and one happy-path test. Explain optional features and commands in README.
