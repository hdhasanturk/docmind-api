# DocMind API

Document storage and chunking service — the foundation layer for a RAG (Retrieval-Augmented Generation) system.

Built with FastAPI, SQLAlchemy, and Docker. Fully tested, type-checked, and layered.

---

## Problem

Large documents cannot be fed directly into an LLM — context windows are limited and cost scales with tokens. Before any retrieval can happen, documents must be stored, split into overlapping chunks, and made queryable.

This service handles that first layer: ingest, chunk, persist, retrieve.

## Architecture

```
┌─────────────────────────────────────────────┐
│  routers/       knows HTTP, not the database │
├─────────────────────────────────────────────┤
│  service.py     knows business rules, not HTTP│
├─────────────────────────────────────────────┤
│  repository.py  knows the database only      │
└─────────────────────────────────────────────┘
```

Dependencies flow one way: router → service → repository. No layer reaches upward.

---

## Quick Start

```bash
docker compose up -d
```

Open http://localhost:8000/docs for the interactive API documentation.

### Local development

```bash
uv sync
uv run uvicorn docmind_api.main:app --reload
```

---

## API Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/health` | Service health check |
| `POST` | `/documents` | Create a document |
| `GET` | `/documents` | List documents (paginated) |
| `GET` | `/documents/{id}` | Get a single document |
| `DELETE` | `/documents/{id}` | Delete a document and its chunks |
| `POST` | `/documents/{id}/chunks` | Split a document into chunks |
| `GET` | `/documents/{id}/chunks` | List a document's chunks |

---

## Design Decisions

### Why overlapping chunks?

A sentence split at a chunk boundary loses meaning. With a 50-character overlap, boundary information appears in both chunks.

```
Without overlap:  ["The capital of Turkey", " is Ankara."]
                  → query "what is the capital?" finds chunk 1, answer is in chunk 2

With overlap:     ["The capital of Turkey", "of Turkey is Ankara."]
                  → chunk 2 contains both question context and answer
```


Retrieval accuracy depends directly on this.

### Why separate `Create` and `Read` schemas?

`DocumentCreate` has no `id` or `created_at` — those are server-generated. A single shared schema would let a client send `{"id": 5}` and overwrite an existing record.

More importantly, `DocumentRead` acts as a whitelist. Fields that exist in the database but are not declared in the schema cannot leak into a response. This makes accidental data exposure structurally impossible rather than a matter of remembering to filter.

### Why `extra="forbid"`?

Pydantic silently drops unknown fields by default. That prevents mass-assignment attacks, but it also swallows typos — a client sending `titel` instead of `title` gets no error, just a missing field.

`forbid` surfaces both cases explicitly.

### Why a layered architecture for seven endpoints?

The separation costs little now and pays off immediately: the service layer can be tested without an HTTP server, and switching from SQLite to PostgreSQL touches only `repository.py` and `database.py`.

### Why dependency injection for the database session?

`Depends(get_db)` lets tests swap the real database for an in-memory one without touching endpoint code:

```python
app.dependency_overrides[get_db] = override_get_db
```

Testability is the entire point of the pattern.

---

## Testing

```bash
uv run pytest -v          # 41 tests
uv run ruff check .       # linting
uv run mypy src           # strict type checking
```

Tests use an isolated in-memory SQLite database per test, with `StaticPool` so the test and the endpoint share the same connection.

---

## Tech Stack

Python 3.12 · FastAPI · Pydantic v2 · SQLAlchemy 2.0 · SQLite · Docker · pytest · ruff · mypy · uv

---

## Roadmap

- [x] Document storage and chunking
- [ ] Embedding generation (sentence-transformers)
- [ ] Semantic search over chunks
- [ ] RAG pipeline with source attribution
- [ ] Retrieval quality metrics (precision@k, MRR)

---

## License

MIT

