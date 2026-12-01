# CLI (`cli.py`)

The `deltacoin` console script (entry point `deltacoin.cli:main`) prints JSON results and returns exit code `0` on success or `2` on a handled error (`ValueError`, `FileNotFoundError`, `JSONDecodeError`).

## Global option
- `--db PATH` — SQLite database path (default `deltacoin.sqlite3`). Must appear before the subcommand.

## Subcommands

Documents:
- `register FILE --title T --category C --license ID --submitter S [--version V] [--parent PID] [--visibility public|restricted|private]` — register a PDF and hash it.
- `verify DOCUMENT_ID` — recompute and compare the file hash.
- `show DOCUMENT_ID` — print one document record.
- `list` — list all documents.
- `tree DOCUMENT_ID` — print the root + descendant tree.

Scoring & credits:
- `score DOCUMENT_ID --criteria JSON --evidence TEXT --reviewer R [--reward-rate F] [--threshold F] [--reward-cap F]` — record a W3rk demo score and capped demo credits. `--criteria` is a JSON object with all six rubric values (0–100).
- `balance ACCOUNT` — show demo-credit balance.

Listings & sales:
- `list-price DOCUMENT_ID --seller S --price P [--currency USD]` — create an asking-price listing.
- `listings` — show open listings.
- `record-sale DOCUMENT_ID --buyer B --seller S --price P [--currency USD] [--sold-at ISO]` — record a completed sale.
- `price-check DOCUMENT_ID [--currency USD] [--minimum 3] [--days 365]` — reference estimate from comparable sales.
- `price-history DOCUMENT_ID` — prior price-check results.

Tokens (simulated):
- `token-create DOCUMENT_ID --owner O` — create an internal simulated token record.
- `token-transfer DOCUMENT_ID --from-owner F --to-owner T` — simulate an internal transfer.
- `token-history DOCUMENT_ID` — show simulated token events.

See the [full reference](../reference.md#clipy) for `main`/`parser`/`emit` details.