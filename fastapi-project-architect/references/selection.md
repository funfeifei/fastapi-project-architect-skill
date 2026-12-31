# Selection and evolution

| Signal | Lite | Enterprise |
|---|---|---|
| Scope | Webhook, small REST, OCR/TTS wrapper, small CRUD | AI gateway, SaaS, RAG platform, billing, multi-tenant |
| Team | Often 1-3 developers | Several contributors or teams |
| Domain | Simple rules and transactions | Complex invariants, workflows, multiple aggregates |
| Structure | Global api/services/repositories | Feature modules, each with layers |
| Repository abstraction | Optional concrete class | Port/interface when valuable |
| UoW/events | Not by default | Optional for multi-repository transactions and integration |

Team size and module counts are heuristics, not hard thresholds. Prefer lite if complexity is uncertain. For a complex domain, enterprise may be appropriate even with one developer.

Upgrade from lite to enterprise incrementally: (1) identify feature boundaries, (2) move one feature's router/schema/service/repository together, (3) extract domain rules and persistence ports only where justified, (4) move SQLAlchemy implementation to module infrastructure, (5) wire dependencies in bootstrap, (6) keep endpoints and migration history stable, (7) repeat by feature. Avoid big-bang rewrites.
