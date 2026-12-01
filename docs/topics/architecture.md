# Architecture

Deltacoin is a single-process local prototype. All state lives in one SQLite database file (default `./deltacoin.sqlite3`, override with the global `--db` flag). There is no server, network, or external service.

## SQLite schema

Created by `Deltacoin._init_db` (`core.py`). Foreign keys are enforced (`PRAGMA foreign_keys = ON`).

- `documents` — `id` (PK), `title`, `category`, `version`, `file_path`, `sha256`, `license_id`, `submitter`, `parent_id` (self-FK -> `documents.id`), `created_at`, `visibility` (default `public`), `status` (default `registered`).
- `reviews` — `id` (PK), `document_id` (FK), `rubric_version`, `score`, `criteria_json`, `evidence`, `reviewer`, `created_at`.
- `credits` — `id` (PK), `account`, `amount`, `reason`, `source_id`, `created_at`.
- `listings` — `id` (PK), `document_id` (FK), `seller`, `price` (CHECK >= 0), `currency`, `status` (default `open`), `created_at`, `closed_at`.
- `sales` — `id` (PK), `document_id` (FK), `buyer`, `seller`, `price` (CHECK >= 0), `currency`, `sold_at`.
- `tokens` — `id` (PK), `document_id` (UNIQUE FK), `owner`, `created_at`. Unique constraint enforces one token record per document.
- `token_events` — `id` (PK), `token_id` (FK), `from_owner` (nullable), `to_owner`, `event`, `created_at`.
- `price_checks` — `id` (PK), `document_id` (FK), `method_version`, `result_json`, `created_at`.

Indexes: `idx_docs_category_license` on `documents(category, license_id)`; `idx_sales_document_currency` on `sales(document_id, currency)`.

## Data flows

- **Register -> verify**: `register_document` validates the file (existence, `%PDF-` header), hashes it, and stores a `documents` row. `verify_document` re-hashes the file on disk and compares to the stored `sha256` (`matches` boolean).
- **Version tree**: each document may reference a `parent_id`. `tree` walks parents to the root (cycle-guarded) and returns a nested children structure.
- **Score -> credits**: `score_document` computes a weighted score from the six `WEIGHTS` criteria, stores a `reviews` row, and — when the score meets `reward_threshold` — writes a capped `credits` row. `credit_balance` sums an account's credits.
- **Sale -> price check**: `record_sale` stores completed sales. `price_check` gathers comparable sales (same `category`, `license_id`, `currency`, within `lookback_days`, excluding the target) and returns a median-based reference estimate, or `insufficient_transaction_data` when too few comparables exist. Every check is persisted to `price_checks` and readable via `price_history`.
- **Token lifecycle**: `create_token_record` creates one token per document plus a `created` event; `transfer_token_record` verifies current ownership, updates the owner, and appends a `transferred` event; `token_history` returns the event log.

## Layering

- `cli.py` parses arguments and calls `Deltacoin` methods, then prints JSON (`emit`).
- `core.py` holds all logic and SQL.
- `__main__.py` enables `python -m deltacoin`.
- `__init__.py` carries package metadata.

See the [full reference](../reference.md) for per-method detail.