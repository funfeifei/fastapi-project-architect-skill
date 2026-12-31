# Enterprise template: modular monolith + clean architecture

```text
fastapi-enterprise-template/
├── src/app/
│   ├── __init__.py
│   ├── main.py
│   ├── bootstrap.py
│   ├── core/
│   │   ├── config.py
│   │   ├── lifespan.py
│   │   ├── logging.py
│   │   ├── security.py
│   │   ├── exceptions.py
│   │   ├── exception_handlers.py
│   │   └── middleware.py
│   ├── api/
│   │   ├── router.py
│   │   └── health.py
│   ├── modules/
│   │   └── example/
│   │       ├── presentation/
│   │       │   ├── router.py
│   │       │   ├── schemas.py
│   │       │   └── dependencies.py
│   │       ├── application/
│   │       │   ├── services.py
│   │       │   ├── commands.py       # optional
│   │       │   ├── queries.py        # optional
│   │       │   └── dto.py
│   │       ├── domain/
│   │       │   ├── entities.py
│   │       │   ├── value_objects.py  # optional
│   │       │   ├── repositories.py   # ports
│   │       │   ├── events.py         # optional
│   │       │   └── exceptions.py
│   │       └── infrastructure/
│   │           ├── orm_models.py
│   │           ├── repositories.py
│   │           └── mappers.py
│   ├── infrastructure/
│   │   ├── database/{base.py,engine.py,session.py,unit_of_work.py}
│   │   ├── cache/redis.py           # optional
│   │   ├── http/client.py
│   │   ├── messaging/               # optional
│   │   ├── storage/                 # optional
│   │   └── observability/           # optional
│   └── shared/
│       ├── pagination.py
│       ├── types.py
│       └── responses.py
├── migrations/versions/
├── tests/{unit,integration,contract,e2e}/
├── scripts/
├── deploy/{Dockerfile,compose.yaml}
├── docs/{architecture.md,development.md,conventions.md}
├── .github/workflows/ci.yml
├── .env.example
├── alembic.ini
├── pyproject.toml
├── uv.lock
└── README.md
```

Dependency rules:
1. Presentation -> Application; Application -> Domain.
2. Infrastructure -> Domain/Application ports. Domain -> nothing framework-specific.
3. Bootstrap wires concrete adapters and sessions; do not import infrastructure implementations into domain.
4. Modules interact via published application interfaces or events, not each other's ORM tables.
5. Define domain entities only for real invariants; for read-only CRUD, a simpler application/repository slice is acceptable.
6. UoW owns commit/rollback across repositories. Never share AsyncSession across concurrent tasks.
7. For billing, keep immutable ledger, idempotency keys, decimal money, price versions, and reconciliation; Redis is not the ledger.
8. Each module owns its tests and schema migration ownership, even if migrations are centrally stored.
