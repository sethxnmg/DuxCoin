# Deltacoin Prototype — Full Reference

Single combined reference for every module and every configuration file. This page is the authoritative detail source; the per-topic and per-module pages summarize and link back here.

## Modules

### `core.py`

Module purpose: defines the `Deltacoin` class (all core logic over a local SQLite database) plus module-level constants and helpers.

Constants:
- `RUBRIC_VERSION = "w3rk-demo-1"` — rubric identifier stored on each review.
- `PRICE_METHOD_VERSION = "comparable-median-1"` — price-check method identifier.
- `WEIGHTS` — dict of the six rubric criteria to their weights: `usability` 0.20, `completeness` 0.15, `safety_evidence` 0.20, `productivity` 0.15, `reusability` 0.15, `network_contribution` 0.15. Weights sum to 1.00.

Helpers:
- `utc_now() -> str` — returns current UTC time as ISO-8601 string (seconds precision).
- `file_sha256(path) -> str` — streams a file in 1 MiB blocks and returns its hex SHA-256 digest.

Class `Deltacoin`:
Docstring: "A local SQLite prototype. Tokens and credits here are simulated records."

- `__init__(self, db_path)` — stores `db_path` as a `Path`, creates parent dirs, initializes the schema.
- `_connect(self) -> sqlite3.Connection` — opens a connection with `sqlite3.Row` rows and `PRAGMA foreign_keys = ON`.
- `_init_db(self) -> None` — creates all tables and indexes if absent (see Architecture for schema).
- `_doc(row) -> dict | None` (static) — converts a row to dict or `None`.
- `register_document(self, file_path, title, category, license_id, submitter, version="1.0", parent_id=None, visibility="public") -> dict` — resolves the path, requires an existing file, validates `visibility` in {public, restricted, private}, requires a `%PDF-` header in the first 1024 bytes, computes SHA-256, inserts a `documents` row (id `doc_<hex16>`), validates optional `parent_id`. Raises `FileNotFoundError`, `ValueError`.
- `get_document(self, doc_id) -> dict` — returns one document; raises `ValueError` if unknown.
- `list_documents(self) -> list[dict]` — all documents, newest first.
- `verify_document(self, doc_id) -> dict` — recomputes the file hash; returns `path_exists`, `registered_sha256`, `current_sha256`, `matches`.
- `tree(self, doc_id) -> dict` — walks `parent_id` links to the root (guards cycles) and builds a nested children tree. Raises `RuntimeError` on a parent cycle.
- `score_document(self, doc_id, criteria, evidence, reviewer, reward_rate=0.10, reward_threshold=70.0, reward_cap=20.0) -> dict` — validates `criteria` keys equal `WEIGHTS` and each value is 0–100, requires non-empty `evidence`, computes weighted score (rounded 2dp), inserts a `reviews` row, and if `score >= reward_threshold` inserts a capped `credits` row (`min(score*reward_rate, reward_cap)`). Returns review details incl. `demo_reward_credits` and a demo notice. Raises `ValueError`.
- `latest_review(self, doc_id) -> dict | None` — most recent review with parsed `criteria`.
- `credit_balance(self, account) -> float` — sum of credits for an account (0 if none).
- `create_listing(self, doc_id, seller, price, currency="USD") -> dict` — inserts an open `listings` row (id `listing_<hex16>`); `price >= 0`. Raises `ValueError`.
- `list_open_listings(self) -> list[dict]` — open listings joined with document fields, newest first.
- `record_sale(self, doc_id, buyer, seller, price, currency="USD", sold_at=None) -> dict` — inserts a `sales` row (id `sale_<hex16>`); `price >= 0`; `sold_at` defaults to now. Raises `ValueError`.
- `price_check(self, doc_id, currency="USD", min_comparables=3, lookback_days=365) -> dict` — collects completed sales in the same `category` + `license_id` + `currency` within the lookback window (excluding the target). If fewer than `min_comparables`, returns `status="insufficient_transaction_data"` with `estimate=None`. Otherwise returns `status="reference_only"` with median estimate and a low/high range (quartiles when >=4 values, else min/max). Persists a `price_checks` row and adds `price_check_id`. Raises `ValueError` for `min_comparables < 1` or `lookback_days < 1`.
- `price_history(self, doc_id) -> list[dict]` — prior price-check results, newest first, each with `price_check_id` and `created_at`.
- `create_token_record(self, doc_id, owner) -> dict` — inserts a `tokens` row (id `token_<hex16>`, unique per document) and a `created` `token_events` row. Raises `ValueError` if a token already exists for the document.
- `transfer_token_record(self, doc_id, from_owner, to_owner) -> dict` — requires an existing token whose `owner == from_owner`, updates owner, appends a `transferred` event. Raises `ValueError` otherwise.
- `token_history(self, doc_id) -> list[dict]` — token events oldest first; empty list if no token.

### `cli.py`

Module purpose: argparse-based command-line interface wrapping `Deltacoin`; prints JSON results.

- `emit(value) -> None` — prints `value` as indented JSON (`ensure_ascii=False`).
- `parser() -> argparse.ArgumentParser` — builds the parser: global `--db` (default `deltacoin.sqlite3`) and all subcommands: `register`, `verify`, `show`, `list`, `tree`, `score`, `balance`, `list-price`, `listings`, `record-sale`, `price-check`, `price-history`, `token-create`, `token-transfer`, `token-history`. See the [CLI topic](topics/cli.md) for each subcommand's arguments.
- `main(argv=None) -> int` — parses args, constructs `Deltacoin(args.db)`, dispatches the subcommand, emits JSON, returns `0`; on `ValueError`/`FileNotFoundError`/`JSONDecodeError` prints `error: ...` to stderr and returns `2`.

### `__main__.py`

Module purpose: enables `python -m deltacoin`. Imports `main` from `.cli` and raises `SystemExit(main())`.

### `__init__.py`

Module purpose: package marker. Docstring: "Deltacoin local prototype. Not a production blockchain or custody system." Defines `__version__ = "0.1.0"`.

### `test_core.py`

Module purpose: unittest suite for `Deltacoin`. Uses a temp dir per test.
- Helpers: `setUp`/`tearDown` (temp dir + fresh `Deltacoin`), `pdf(name, extra)` (writes a minimal PDF), `register(...)` (registers a PDF).
- Tests: `test_register_verify_and_detect_tamper`, `test_reject_non_pdf`, `test_version_tree_links_child_to_root`, `test_score_and_per_review_reward_cap`, `test_price_check_requires_minimum_comparables_then_returns_median`, `test_listing_is_not_counted_as_completed_sale`, `test_simulated_token_requires_current_owner`.

## Configuration

### `pyproject.toml`
- `[build-system]` — `requires = ["setuptools>=68"]`, `build-backend = "setuptools.build_meta"`.
- `[project]` — `name = "deltacoin-prototype"`, `version = "0.1.0"`, description, `requires-python = ">=3.10"`, `dependencies = []` (no third-party deps).
- `[project.scripts]` — `deltacoin = "deltacoin.cli:main"` (console script).
- `[tool.setuptools]` — `packages = ["deltacoin"]`.
- `[tool.setuptools.package-dir]` — `deltacoin = "."` (maps the `deltacoin` package to the repo root, matching the flat layout).

### `.gitignore`
Patterns: `__pycache__/`, `*.py[cod]`, `*.sqlite3`, `.venv/`, `venv/`, `build/`, `dist/`, `*.egg-info/`, `.coverage`.

### `w3rk-demo-v1.json`
- `rubric_version` = `w3rk-demo-1`; `purpose` = demonstration-only disclaimer.
- `criteria` — six criteria each with `weight` and `description` (matches `WEIGHTS` in `core.py`).
- `rating_scale` = 0–100 inclusive; `formula` = weighted arithmetic mean of all six ratings.
- `demo_reward` — `score_threshold` 70, `credits_per_score_point` 0.1, `maximum_credits_per_review` 20, plus a notice that credits are local accounting entries.

### `SKILL.md`
Deep-research skill notes (YAML frontmatter `name: deep-research`). A repository artifact, not application configuration; it does not affect the Deltacoin runtime.

## See also
- [Architecture](topics/architecture.md)
- [Core API](topics/core.md)
- [CLI](topics/cli.md)
- [Configuration](topics/configuration.md)