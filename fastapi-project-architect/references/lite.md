# Lite template: lightweight layered architecture

```text
fastapi-lite-template/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── core/
│   │   ├── config.py
│   │   ├── logging.py
│   │   ├── exceptions.py
│   │   └── dependencies.py
│   ├── api/
│   │   ├── router.py
│   │   ├── health.py
│   │   └── v1/example.py
│   ├── schemas/example.py
│   ├── services/example.py
│   ├── repositories/example.py       # optional
│   ├── models/example.py             # optional ORM
│   └── db/
│       ├── base.py                  # optional
│       └── session.py               # optional
├── alembic/versions/                # only if DB enabled
├── tests/conftest.py
├── tests/test_health.py
├── Dockerfile
├── compose.yaml                     # optional
├── .env.example
├── pyproject.toml
├── uv.lock
└── README.md
```

- `api`: HTTP parsing, Depends, status codes, response mapping.
- `schemas`: Pydantic request/response DTOs.
- `services`: business use cases, orchestration and transaction ownership.
- `repositories`: SQL queries and persistence, no HTTP or commits without explicit transaction contract.
- `models`: ORM persistence entities, never return directly as public API by default.
- `core`: settings, lifespan, error handling, logging.
- Avoid empty directories and premature abstractions. Remove DB-related files if the project does not need a database.
- Use `/api/v1` for ordinary versioned endpoints, but preserve `/v1` for OpenAI-compatible proxy endpoints.
