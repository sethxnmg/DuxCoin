# Module: `test_core.py`

Purpose: unittest suite for `Deltacoin`. Each test uses a fresh temp directory and database. Full context: [full reference](../reference.md#test_corepy).

## Imports
`tempfile`, `unittest`, `pathlib.Path`, `from deltacoin.core import Deltacoin, WEIGHTS`.

## Constants
- `MINIMAL_PDF` — a minimal valid `%PDF-1.4 ... %%EOF` byte string.

## Class `DeltacoinPrototypeTests(unittest.TestCase)`
Helpers:
- `setUp` / `tearDown` — create/cleanup a temp dir and a fresh `Deltacoin`.
- `pdf(name, extra=b"")` — write `MINIMAL_PDF + extra` to a file, return its path.
- `register(name, title="Spec", category="mechanical", license_id="license-v1", parent_id=None)` — register a PDF as `test-user`.

Tests (7):
- `test_register_verify_and_detect_tamper` — verify matches, then tamper and confirm mismatch.
- `test_reject_non_pdf` — non-PDF file raises "does not appear to be a PDF".
- `test_version_tree_links_child_to_root` — child tree resolves to root with child listed.
- `test_score_and_per_review_reward_cap` — score 100 with cap 7 yields 7 credits and correct rubric version.
- `test_price_check_requires_minimum_comparables_then_returns_median` — insufficient data below minimum, median (100) once met; history length 2; `min_comparables=0` raises.
- `test_listing_is_not_counted_as_completed_sale` — a listing does not count as a sale for price checks.
- `test_simulated_token_requires_current_owner` — create token, wrong owner rejected, correct transfer yields `created` then `transferred` events.

Run: `python -m unittest test_core -v`.