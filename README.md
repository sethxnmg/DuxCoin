# Deltacoin Prototype

Local Python prototype for **document provenance, W3rk scoring, reference price checks, and simulated token records**.

Deltacoin registers PDF files, records SHA-256 fingerprints and version lineage, applies a demo scoring rubric with capped demo credits, checks reference prices from comparable completed sales, and simulates token ownership/transfer records in a local SQLite database.

> **Prototype disclaimer**
>
> This repository is a local prototype for review and experimentation. It is **not** a blockchain, cryptocurrency, wallet, custody provider, decentralized network, confidential file service, legal rights registry, safety certification, investment product, or production appraisal engine.
>
> - Tokens and credits are **simulated local SQLite records**.
> - Demo credits are **not** transferable tokens, money, or proof of objective value.
> - A file hash proves file identity for the exact bytes registered; it does **not** prove authorship, ownership, safety, or legal rights.
> - Price checks are **reference-only** outputs from comparable completed sales; they are **not** appraisals or guaranteed sale prices.

## Table of contents

- [Features](#features)
- [Repository layout](#repository-layout)
- [Requirements](#requirements)
- [Installation](#installation)
- [Quickstart](#quickstart)
- [CLI reference](#cli-reference)
- [Python API](#python-api)
- [Data model](#data-model)
- [Scoring rubric](#scoring-rubric)
- [Price checks](#price-checks)
- [Simulated tokens](#simulated-tokens)
- [Configuration](#configuration)
- [Testing](#testing)
- [Documentation](#documentation)
- [Limitations and non-goals](#limitations-and-non-goals)

## Features

- **PDF registration** — stores document metadata, local file path, SHA-256 fingerprint, license, submitter, visibility, and optional parent version.
- **Integrity verification** — recalculates the current file hash and reports whether it matches the registered hash.
- **Version lineage** — links revisions/derivatives by `parent_id` and renders a root-to-descendant tree.
- **W3rk demo scoring** — computes a weighted score from six explicit 0–100 criteria, requires evidence, and records reviews.
- **Capped demo credits** — awards local demo credits when a score meets the threshold, capped per review.
- **Listings and completed sales** — stores asking-price listings separately from completed-sale records.
- **Comparable-sale price checks** — computes a median reference estimate from comparable completed sales with minimum-count and lookback controls; persists every check.
- **Simulated token records** — creates one internal token record per document and records transfer history in SQLite.
- **JSON CLI output** — commands emit JSON for scripting; handled errors return exit code `2`.
- **Standard library only** — no third-party runtime dependencies.

## Repository layout

```text
DuxCoin/
├── README.md                         # Project overview and usage
├── pyproject.toml                    # Build/package config and console script
├── .gitignore                        # Ignored local/build artifacts
├── w3rk-demo-v1.json                 # Demo scoring rubric definition
├── core.py                           # Deltacoin class, SQLite schema, core logic
├── cli.py                            # argparse CLI
├── __main__.py                       # `python -m deltacoin` entry point
├── __init__.py                       # Package metadata (__version__)
├── test_core.py                      # unittest suite
├── docs/
│   ├── reference.md                  # Combined module/config reference
│   ├── topics/
│   │   ├── architecture.md
│   │   ├── core.md
│   │   ├── cli.md
│   │   └── configuration.md
│   └── modules/
│       ├── core.md
│       ├── cli.md
│       ├── __main__.md
│       ├── __init__.md
│       └── test_core.md
├── Deltacoin_ Full Platform Design.md
├── Deltacoin scripted prototype.md
├── Deltacoin Platform Design_ Research-Based Draft.md
├── Deltacoin and W3rk_ Research Review of the Full Design.md
└── Deltacoin_ What Each Practical Point Means and How Sound It Is.md
```

The repo also contains background research notes (`pasted_content*.txt`), an archived snapshot (`deltacoin-working-repo.zip`), and `SKILL.md` (a repository artifact, not app configuration).

## Requirements

- Python **3.10+**
- SQLite (included with Python standard library)
- No third-party Python packages

## Installation

From the repository root:

```sh
# Editable install (adds the `deltacoin` console script)
pip install -e .
```

Windows launcher / alternate invocations:

```powershell
py -3 -m pip install -e .
# or
python -m pip install -e .
```

The package is configured in `pyproject.toml` as `deltacoin-prototype` version `0.1.0`, with console script:

```toml
[project.scripts]
deltacoin = "deltacoin.cli:main"
```

## Quickstart

```sh
# Show CLI help
deltacoin --help

# Register a PDF
deltacoin register path/to/file.pdf \
  --title "Spec" \
  --category mechanical \
  --license license-v1 \
  --submitter alice \
  --version 1.0 \
  --visibility public

# Verify integrity
deltacoin verify <document_id>

# Show document / list / tree
deltacoin show <document_id>
deltacoin list
deltacoin tree <document_id>

# Score a document (all six rubric criteria required)
deltacoin score <document_id> \
  --criteria '{"usability":90,"completeness":85,"safety_evidence":80,"productivity":75,"reusability":88,"network_contribution":70}' \
  --evidence "Reviewed by demo checklist" \
  --reviewer alice

# Check demo credit balance
deltacoin balance alice
```

The default database is `./deltacoin.sqlite3`. Use `--db` before the subcommand to select another database:

```sh
deltacoin --db ./my.sqlite3 list
```

## CLI reference

Global option:

| Option | Default | Description |
|---|---:|---|
| `--db PATH` | `deltacoin.sqlite3` | SQLite database path. Must appear before the subcommand. |

### Documents

| Command | Purpose | Key arguments |
|---|---|---|
| `register FILE` | Register a PDF and compute SHA-256 | `--title`, `--category`, `--license`, `--submitter`, `--version` (default `1.0`), `--parent`, `--visibility public|restricted|private` |
| `verify DOCUMENT_ID` | Recompute hash and compare to registered hash | `DOCUMENT_ID` |
| `show DOCUMENT_ID` | Print one document record | `DOCUMENT_ID` |
| `list` | List registered documents | none |
| `tree DOCUMENT_ID` | Show root and descendant version tree | `DOCUMENT_ID` |

### Scoring and credits

| Command | Purpose | Key arguments |
|---|---|---|
| `score DOCUMENT_ID` | Record W3rk demo score and capped demo credits | `--criteria JSON`, `--evidence TEXT`, `--reviewer R`, `--reward-rate F` (0.10), `--threshold F` (70.0), `--reward-cap F` (20.0) |
| `balance ACCOUNT` | Show demo-credit balance | `ACCOUNT` |

`--criteria` must be a JSON object containing exactly these keys, each `0-100`:

```json
{
  "usability": 0,
  "completeness": 0,
  "safety_evidence": 0,
  "productivity": 0,
  "reusability": 0,
  "network_contribution": 0
}
```

### Listings and sales

| Command | Purpose | Key arguments |
|---|---|---|
| `list-price DOCUMENT_ID` | Create asking-price listing | `--seller`, `--price`, `--currency` (USD) |
| `listings` | Show open listings | none |
| `record-sale DOCUMENT_ID` | Record completed sale sample | `--buyer`, `--seller`, `--price`, `--currency` (USD), `--sold-at` ISO timestamp |

### Price checks

| Command | Purpose | Key arguments |
|---|---|---|
| `price-check DOCUMENT_ID` | Reference estimate from comparable completed sales | `--currency` (USD), `--minimum` (3), `--days` (365) |
| `price-history DOCUMENT_ID` | Show prior price-check results | `DOCUMENT_ID` |

### Simulated tokens

| Command | Purpose | Key arguments |
|---|---|---|
| `token-create DOCUMENT_ID` | Create internal simulated token record | `--owner` |
| `token-transfer DOCUMENT_ID` | Simulate internal token transfer | `--from-owner`, `--to-owner` |
| `token-history DOCUMENT_ID` | Show token event history | `DOCUMENT_ID` |

### Exit behavior

- `0` — success; result emitted as JSON to stdout.
- `2` — handled error (`ValueError`, `FileNotFoundError`, `JSONDecodeError`); message printed to stderr as `error: ...`.

## Python API

The core API lives in `core.py` as class `Deltacoin`.

```python
from deltacoin.core import Deltacoin

app = Deltacoin("deltacoin.sqlite3")
```

### Constants

| Name | Value | Purpose |
|---|---|---|
| `RUBRIC_VERSION` | `"w3rk-demo-1"` | Stored on review records |
| `PRICE_METHOD_VERSION` | `"comparable-median-1"` | Stored on price-check records |
| `WEIGHTS` | rubric dict | Six criteria weights, summing to 1.00 |

### Document methods

| Method | Description |
|---|---|
| `register_document(file_path, title, category, license_id, submitter, version="1.0", parent_id=None, visibility="public")` | Validates file/PDF header, computes SHA-256, inserts document. |
| `get_document(doc_id)` | Returns a document dict or raises `ValueError`. |
| `list_documents()` | Returns documents newest first. |
| `verify_document(doc_id)` | Recomputes hash; returns `path_exists`, hashes, and `matches`. |
| `tree(doc_id)` | Returns root+descendant tree; guards against parent cycles. |

### Scoring and credits

| Method | Description |
|---|---|
| `score_document(doc_id, criteria, evidence, reviewer, reward_rate=0.10, reward_threshold=70.0, reward_cap=20.0)` | Validates criteria/evidence, stores review, awards capped demo credits at/above threshold. |
| `latest_review(doc_id)` | Returns most recent review with parsed criteria. |
| `credit_balance(account)` | Returns summed demo credits for account. |

### Listings, sales, and price checks

| Method | Description |
|---|---|
| `create_listing(doc_id, seller, price, currency="USD")` | Creates open listing. |
| `list_open_listings()` | Lists open listings joined with document fields. |
| `record_sale(doc_id, buyer, seller, price, currency="USD", sold_at=None)` | Records completed sale. |
| `price_check(doc_id, currency="USD", min_comparables=3, lookback_days=365)` | Computes comparable-sale median reference or insufficient-data result; persists check. |
| `price_history(doc_id)` | Returns persisted price checks newest first. |

### Simulated tokens

| Method | Description |
|---|---|
| `create_token_record(doc_id, owner)` | Creates one token record per document and a `created` event. |
| `transfer_token_record(doc_id, from_owner, to_owner)` | Verifies current owner, updates owner, appends `transferred` event. |
| `token_history(doc_id)` | Returns token events oldest first; empty list if no token. |

## Data model

SQLite schema is created automatically by `Deltacoin._init_db()` with foreign keys enabled.

| Table | Purpose | Key fields |
|---|---|---|
| `documents` | Registered PDF metadata and provenance | `id`, `title`, `category`, `version`, `file_path`, `sha256`, `license_id`, `submitter`, `parent_id`, `visibility`, `status` |
| `reviews` | W3rk demo review records | `document_id`, `rubric_version`, `score`, `criteria_json`, `evidence`, `reviewer` |
| `credits` | Demo credit ledger entries | `account`, `amount`, `reason`, `source_id` |
| `listings` | Asking-price listings | `document_id`, `seller`, `price`, `currency`, `status`, `closed_at` |
| `sales` | Completed sale samples | `document_id`, `buyer`, `seller`, `price`, `currency`, `sold_at` |
| `tokens` | One simulated token per document | `document_id` UNIQUE, `owner` |
| `token_events` | Token lifecycle events | `token_id`, `from_owner`, `to_owner`, `event` |
| `price_checks` | Persisted price-check results | `document_id`, `method_version`, `result_json` |

Indexes:

- `idx_docs_category_license` on `documents(category, license_id)`
- `idx_sales_document_currency` on `sales(document_id, currency)`

## Scoring rubric

Defined in `w3rk-demo-v1.json` and mirrored by `core.WEIGHTS`.

| Criterion | Weight | Description |
|---|---:|---|
| `usability` | 0.20 | Can intended users apply the document? |
| `completeness` | 0.15 | Does it include required information? |
| `safety_evidence` | 0.20 | Are relevant safety claims supported by evidence? Not safety certification. |
| `productivity` | 0.15 | Evidence of time/effort/cost/error-rate improvement? |
| `reusability` | 0.15 | Can others reuse/build on it under applicable rights? |
| `network_contribution` | 0.15 | Evidence of verified use or support of related work? |

Scoring behavior:

- Formula: weighted arithmetic mean of all six ratings.
- Rating scale: `0-100` inclusive.
- Evidence is required.
- Default demo reward: threshold `70`, `0.1` credits per score point, max `20` credits per review.
- Credits are local prototype accounting entries, not transferable tokens or money.

## Price checks

`price_check` builds a comparable-sale set using completed `sales` rows that match:

- same document `category`
- same exact `license_id`
- same `currency`
- `sold_at >= now - lookback_days`
- excluding the target document itself

Results:

- **Insufficient data** — if comparable count < `min_comparables`, returns `status="insufficient_transaction_data"`, `estimate=None`, and a caveat. No precise estimate is fabricated.
- **Reference only** — otherwise returns `status="reference_only"`, median `estimate`, and `range`.
  - `range` uses quartiles when >= 4 comparables; otherwise min/max.
  - `confidence` is `"moderate"` for < 5 comparables, otherwise `"higher (relative only; not a statistical guarantee)"`.

Every price check is persisted to `price_checks` and can be read with `price_history`.

## Simulated tokens

Token records are **internal SQLite records only**:

- `token-create` inserts one token row per document and a `created` event.
- `token-transfer` requires `--from-owner` to match the current owner, updates owner, and records a `transferred` event.
- `token-history` returns the event log.

There is no blockchain transaction, wallet signature, custody, or on-chain asset.

## Configuration

| File | Role |
|---|---|
| `pyproject.toml` | Package metadata (`deltacoin-prototype`, `0.1.0`), Python `>=3.10`, console script, setuptools flat-layout mapping (`deltacoin = "."`). |
| `.gitignore` | Ignores `__pycache__/`, `*.py[cod]`, `*.sqlite3`, virtualenvs, build/dist artifacts, coverage. |
| `w3rk-demo-v1.json` | Human-readable rubric/reward definition; keep aligned with `core.WEIGHTS` and scoring behavior. |
| `SKILL.md` | Repository research-skill artifact; not used by runtime. |

Runtime configuration is intentionally small: pass `--db PATH` to select the SQLite database.

## Testing

Run the unit test suite from the repository root:

```sh
python -m unittest test_core -v
```

Windows alternatives:

```powershell
py -3 -m unittest test_core -v
```

Current tests cover:

- register/verify/tamper detection
- non-PDF rejection
- version tree parent/root resolution
- score calculation and per-review reward cap
- price-check minimum comparables, median/range, and history
- listings not counted as completed sales
- token owner validation and transfer history

## Documentation

Detailed docs are in [`docs/`](docs/):

- [Full reference](docs/reference.md)
- Topics: [Architecture](docs/topics/architecture.md), [Core API](docs/topics/core.md), [CLI](docs/topics/cli.md), [Configuration](docs/topics/configuration.md)
- Modules: [core.py](docs/modules/core.md), [cli.py](docs/modules/cli.md), [`__main__.py`](docs/modules/__main__.md), [`__init__.py`](docs/modules/__init__.md), [test_core.py](docs/modules/test_core.md)

Design/background notes:

- [Deltacoin_ Full Platform Design.md](Deltacoin_%20Full%20Platform%20Design.md)
- [Deltacoin scripted prototype.md](Deltacoin%20scripted%20prototype.md)
- [Deltacoin Platform Design_ Research-Based Draft.md](Deltacoin%20Platform%20Design_%20Research-Based%20Draft.md)
- [Deltacoin and W3rk_ Research Review of the Full Design.md](Deltacoin%20and%20W3rk_%20Research%20Review%20of%20the%20Full%20Design.md)
- [Deltacoin_ What Each Practical Point Means and How Sound It Is.md](Deltacoin_%20What%20Each%20Practical%20Point%20Means%20and%20How%20Sound%20It%20Is.md)

## Limitations and non-goals

- **Local prototype only** — no authentication, authorization, multi-user security model, or production hardening.
- **No blockchain** — token/credit records are local SQLite rows.
- **No custody/payments** — no wallet, key management, payment rails, or compliance workflow.
- **No managed file storage** — the app records local file paths; it does not copy PDFs into managed storage.
- **No malware/PDF content scanning** — registration checks for a `%PDF-` header in the first 1024 bytes only.
- **No rights enforcement** — license IDs are metadata; the prototype does not enforce legal rights.
- **No validated appraisal model** — price checks are simple comparable-sale medians with explicit caveats.
- **No sensitive-data protections** — do not use this prototype with confidential documents.
