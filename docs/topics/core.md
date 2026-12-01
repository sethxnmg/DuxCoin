# Core API (`core.py`)

The `Deltacoin` class is the entire core. Each method operates on a local SQLite database. Full signatures, exceptions, and side effects are in the [full reference](../reference.md#corepy).

## Constants
- `RUBRIC_VERSION = "w3rk-demo-1"`
- `PRICE_METHOD_VERSION = "comparable-median-1"`
- `WEIGHTS` — six criteria weights (usability .20, completeness .15, safety_evidence .20, productivity .15, reusability .15, network_contribution .15).

## Helpers
- `utc_now()` — current UTC ISO-8601 (seconds).
- `file_sha256(path)` — streaming hex SHA-256 of a file.

## API by concern

Documents:
- `register_document(file_path, title, category, license_id, submitter, version="1.0", parent_id=None, visibility="public")` — validate + hash + insert. Raises `FileNotFoundError`/`ValueError`.
- `get_document(doc_id)` / `list_documents()`.
- `verify_document(doc_id)` — recompute hash, report `matches`.
- `tree(doc_id)` — root + nested children; raises `RuntimeError` on parent cycle.

Scoring & credits:
- `score_document(doc_id, criteria, evidence, reviewer, reward_rate=0.10, reward_threshold=70.0, reward_cap=20.0)` — weighted score + capped demo credits.
- `latest_review(doc_id)` / `credit_balance(account)`.

Listings & sales:
- `create_listing(doc_id, seller, price, currency="USD")` / `list_open_listings()`.
- `record_sale(doc_id, buyer, seller, price, currency="USD", sold_at=None)`.

Price checks:
- `price_check(doc_id, currency="USD", min_comparables=3, lookback_days=365)` — median of comparables or insufficient-data result.
- `price_history(doc_id)`.

Tokens (simulated):
- `create_token_record(doc_id, owner)` — one per document.
- `transfer_token_record(doc_id, from_owner, to_owner)` — ownership-checked.
- `token_history(doc_id)`.

All credits and tokens are simulated local records, not money or on-chain assets.