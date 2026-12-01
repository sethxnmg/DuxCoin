# Deltacoin scripted prototype

A small, dependency-free Python prototype of the scripted parts of the Deltacoin concept. It runs locally with SQLite and Python 3.10+. It is designed for review and experimentation—not production use.

## Included

- **PDF registration:** stores metadata and the file path; calculates SHA-256 over the exact file bytes.
- **Seed hash and provenance:** the first record is the root; revisions can point to a parent; `tree` prints the registered lineage.
- **Integrity verification:** recalculates a document's current hash and compares it with the registered hash.
- **W3rk demonstration rubric:** calculates a weighted score from six explicitly supplied 0–100 ratings and records evidence text, reviewer, and rubric version.
- **Capped demonstration rewards:** awards local, non-transferable demo credits only at/above the threshold and caps credits per review. These are not Deltacoin tokens or money.
- **PDF price-check anchor:** uses completed-sale records for documents with the same category, exact license ID, and currency during a lookback window. With at least three comparables it reports the median and observed range; below that threshold it returns `insufficient_transaction_data` with no estimate. Utility scores are stored separately and do not change the sale-based calculation.
- **Marketplace records:** stores seller asking-price listings separately from completed sales.
- **Simulated token registry:** records a document-token owner and transfer history in SQLite. No on-chain transaction occurs.
- **Tests:** standard-library `unittest` checks core flow and caveats.

## Not included (important)

This is **not** a blockchain, cryptocurrency, wallet, custody provider, decentralized network, confidential file service, legal rights registry, safety certification, investment product, or production appraisal engine. Token creation and transfers are internal database records. Demo credits have no monetary value. There is no user authentication, encryption, role-based access control, real license enforcement, AI evaluation, human reviewer workflow, oracle, payment processing, PDF malware scanning, or secure upload endpoint.

The prototype records local file paths rather than copying PDFs into managed storage. Keep sensitive documents out of this demo. The simple price-check method is a transparent example, not a validated market valuation: it only compares recent completed sales with matching category/license/currency. It does not correct for document quality, utility, demand, rights differences beyond the exact license identifier, or liquidity. Do not use its estimates for financial decisions.

## Run locally

From this directory:

```bash
python3 --version
python3 -m unittest discover -s tests -v
python3 -m deltacoin --help
```

No third-party package is required. The default database is `./deltacoin.sqlite3`; select another file with `--db`.

Optional editable install:

```bash
python3 -m pip install -e .
deltacoin --help
```

## Quick start

Register a PDF. The file needs a `%PDF-` signature within its first 1,024 bytes:

```bash
python3 -m deltacoin --db demo.sqlite3 register ./design.pdf \
  --title "Assembly specification" \
  --category "mechanical-specification" \
  --license "internal-review-only-v1" \
  --submitter "account-alex" \
  --version "1.0" \
  --visibility private
```

The command returns a generated `doc_...` ID and its SHA-256 hash. Use that ID in later commands:

```bash
python3 -m deltacoin --db demo.sqlite3 verify doc_ID
python3 -m deltacoin --db demo.sqlite3 show doc_ID
python3 -m deltacoin --db demo.sqlite3 tree doc_ID
python3 -m deltacoin --db demo.sqlite3 list
```

Register a revision by pointing it at its parent. It receives a fresh hash and record; the first record is not overwritten:

```bash
python3 -m deltacoin --db demo.sqlite3 register ./design-v2.pdf \
  --title "Assembly specification" \
  --category "mechanical-specification" \
  --license "internal-review-only-v1" \
  --submitter "account-sam" \
  --version "2.0" \
  --parent doc_PARENT_ID
```

## W3rk demo score

The prototype requires all six criteria, each from 0 to 100. It computes a weighted mean using the rubric file `benchmarks/w3rk-demo-v1.json`. For example:

```bash
python3 -m deltacoin --db demo.sqlite3 score doc_ID \
  --criteria '{"usability":80,"completeness":90,"safety_evidence":70,"productivity":75,"reusability":80,"network_contribution":60}' \
  --evidence "Reviewer notes: test report T-12; two independent reuse examples." \
  --reviewer "reviewer-1"
```

Default reward rule for this demo: score at least 70 earns `score × 0.10` demo credits, capped at 20 credits per review. The threshold, rate, and cap can be changed on the command line. The arithmetic is scripted; the ratings and evidence are supplied by the caller. It does not independently validate those claims, and credits are not a token:

```bash
python3 -m deltacoin --db demo.sqlite3 balance reviewer-1
```

## Price check and marketplace

Create an asking-price listing (not a completed sale):

```bash
python3 -m deltacoin --db demo.sqlite3 list-price doc_ID \
  --seller account-alex --price 125 --currency USD
python3 -m deltacoin --db demo.sqlite3 listings
```

Record completed transactions as observed price samples:

```bash
python3 -m deltacoin --db demo.sqlite3 record-sale doc_COMPARABLE_ID \
  --buyer account-b --seller account-a --price 100 --currency USD
```

Request a price check:

```bash
python3 -m deltacoin --db demo.sqlite3 price-check doc_ID \
  --currency USD --minimum 3 --days 365
python3 -m deltacoin --db demo.sqlite3 price-history doc_ID
```

The check matches sales by category, exact license ID, currency, time window, and excludes the target document. Three or more comparable sales produce a median and a range. Fewer produce no estimate. Prior checks are stored as snapshots and can be listed with `price-history`. This is only an example of a transparent **reference anchor**, not a guaranteed sale price or a formal appraisal. The utility score does not mechanically change the estimate.

## Simulated token records

```bash
python3 -m deltacoin --db demo.sqlite3 token-create doc_ID --owner account-alex
python3 -m deltacoin --db demo.sqlite3 token-transfer doc_ID \
  --from-owner account-alex --to-owner account-b
python3 -m deltacoin --db demo.sqlite3 token-history doc_ID
```

These commands update one local SQLite ownership field and an event log. They do not create, mint, or transfer an on-chain asset and do not convey intellectual-property rights.

## Data and reset

The SQLite database is persistent. To start over, stop using the database and delete the selected `.sqlite3` file. The prototype does not delete source PDFs. Do not put confidential data in the database: it has no encryption, authentication, access-control, backup, or secure-erasure features.

## Design boundaries

- SHA-256 match means byte-identical to the registered file; it does not prove authorship or correctness.
- Parent links show asserted relationships recorded in the registry; they are not independent legal proof.
- W3rk scoring is a manual rubric calculation, not an AI auditor or safety certification.
- Price check is based on comparable recorded sales only and may have no result when data are sparse.
- Asking prices, completed sales, utility scores, and price-check estimates are separate data.
- The token ledger is simulated in SQLite; there is no blockchain consensus or cryptographic wallet.
- “private” is only a metadata label in this prototype; it does not encrypt or restrict file access.
