# Module: `core.py`

Purpose: defines the `Deltacoin` class (all core logic over local SQLite) plus constants and helpers. Full per-symbol detail: [full reference](../reference.md#corepy).

## Imports
`hashlib`, `json`, `sqlite3`, `statistics`, `uuid`, `datetime` (datetime/timezone/timedelta), `pathlib.Path`, `typing.Any`. Standard library only.

## Constants
- `RUBRIC_VERSION = "w3rk-demo-1"`
- `PRICE_METHOD_VERSION = "comparable-median-1"`
- `WEIGHTS` — {usability:0.20, completeness:0.15, safety_evidence:0.20, productivity:0.15, reusability:0.15, network_contribution:0.15}.

## Functions
- `utc_now() -> str` — current UTC ISO-8601 (seconds).
- `file_sha256(path) -> str` — streaming hex SHA-256 (1 MiB blocks).

## Class `Deltacoin`
"A local SQLite prototype. Tokens and credits here are simulated records."

Construction/internal:
- `__init__(db_path)` — set path, make parent dirs, init schema.
- `_connect()` — connection with `sqlite3.Row` + foreign keys ON.
- `_init_db()` — create tables/indexes.
- `_doc(row)` (static) — row -> dict | None.

Documents:
- `register_document(file_path, title, category, license_id, submitter, version="1.0", parent_id=None, visibility="public") -> dict` — validate file + `%PDF-` header, hash, insert; raises `FileNotFoundError`/`ValueError`.
- `get_document(doc_id) -> dict`; `list_documents() -> list[dict]`.
- `verify_document(doc_id) -> dict` — recompute hash, return `matches`.
- `tree(doc_id) -> dict` — root + nested children; `RuntimeError` on cycle.

Scoring/credits:
- `score_document(doc_id, criteria, evidence, reviewer, reward_rate=0.10, reward_threshold=70.0, reward_cap=20.0) -> dict` — weighted score, capped demo credits; `ValueError` on bad input.
- `latest_review(doc_id) -> dict | None`; `credit_balance(account) -> float`.

Listings/sales:
- `create_listing(doc_id, seller, price, currency="USD") -> dict`.
- `list_open_listings() -> list[dict]`.
- `record_sale(doc_id, buyer, seller, price, currency="USD", sold_at=None) -> dict`.

Price checks:
- `price_check(doc_id, currency="USD", min_comparables=3, lookback_days=365) -> dict` — median reference or insufficient-data.
- `price_history(doc_id) -> list[dict]`.

Tokens (simulated):
- `create_token_record(doc_id, owner) -> dict`; `transfer_token_record(doc_id, from_owner, to_owner) -> dict`; `token_history(doc_id) -> list[dict]`.