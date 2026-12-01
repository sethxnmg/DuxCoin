from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from .core import Deltacoin, WEIGHTS


def emit(value: Any) -> None:
    print(json.dumps(value, indent=2, ensure_ascii=False))


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="deltacoin", description="Local Deltacoin design prototype")
    p.add_argument("--db", default="deltacoin.sqlite3", help="SQLite database path (default: ./deltacoin.sqlite3)")
    sub = p.add_subparsers(dest="command", required=True)

    s = sub.add_parser("register", help="Register a PDF and calculate its SHA-256 fingerprint")
    s.add_argument("file")
    s.add_argument("--title", required=True)
    s.add_argument("--category", required=True)
    s.add_argument("--license", required=True, dest="license_id")
    s.add_argument("--submitter", required=True)
    s.add_argument("--version", default="1.0")
    s.add_argument("--parent")
    s.add_argument("--visibility", choices=["public", "restricted", "private"], default="public")

    s = sub.add_parser("verify", help="Recalculate a registered file hash")
    s.add_argument("document_id")
    s = sub.add_parser("show", help="Show one document record")
    s.add_argument("document_id")
    sub.add_parser("list", help="List registered documents")
    s = sub.add_parser("tree", help="Show the registered root and descendant tree")
    s.add_argument("document_id")

    s = sub.add_parser("score", help="Record a W3rk demo score and capped-rule demo credits")
    s.add_argument("document_id")
    s.add_argument("--criteria", required=True, help="JSON object with all six rubric values (0-100)")
    s.add_argument("--evidence", required=True, help="What evidence supports the ratings")
    s.add_argument("--reviewer", required=True)
    s.add_argument("--reward-rate", type=float, default=0.10, help="Demo credits per score point; default 0.10")
    s.add_argument("--threshold", type=float, default=70.0, help="Minimum score for demo credits")
    s.add_argument("--reward-cap", type=float, default=20.0, help="Maximum demo credits per review; default 20")
    s = sub.add_parser("balance", help="Show demo-credit balance for an account")
    s.add_argument("account")

    s = sub.add_parser("list-price", help="Create a seller asking-price listing")
    s.add_argument("document_id")
    s.add_argument("--seller", required=True)
    s.add_argument("--price", required=True, type=float)
    s.add_argument("--currency", default="USD")
    sub.add_parser("listings", help="Show open listings")

    s = sub.add_parser("record-sale", help="Record a completed-sale sample for price checks")
    s.add_argument("document_id")
    s.add_argument("--buyer", required=True)
    s.add_argument("--seller", required=True)
    s.add_argument("--price", required=True, type=float)
    s.add_argument("--currency", default="USD")
    s.add_argument("--sold-at", help="ISO timestamp; default current UTC time")
    s = sub.add_parser("price-check", help="Estimate a reference anchor from comparable completed sales")
    s.add_argument("document_id")
    s.add_argument("--currency", default="USD")
    s.add_argument("--minimum", type=int, default=3, help="Minimum comparable sales; default 3")
    s.add_argument("--days", type=int, default=365, help="Lookback period; default 365 days")
    s = sub.add_parser("price-history", help="Show prior price-check results for a document")
    s.add_argument("document_id")

    s = sub.add_parser("token-create", help="Create an internal simulated token record")
    s.add_argument("document_id")
    s.add_argument("--owner", required=True)
    s = sub.add_parser("token-transfer", help="Simulate internal transfer of a token record")
    s.add_argument("document_id")
    s.add_argument("--from-owner", required=True)
    s.add_argument("--to-owner", required=True)
    s = sub.add_parser("token-history", help="Show simulated token record events")
    s.add_argument("document_id")
    return p


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    app = Deltacoin(args.db)
    try:
        if args.command == "register":
            result = app.register_document(args.file, args.title, args.category, args.license_id,
                                           args.submitter, args.version, args.parent, args.visibility)
        elif args.command == "verify":
            result = app.verify_document(args.document_id)
        elif args.command == "show":
            result = app.get_document(args.document_id)
        elif args.command == "list":
            result = app.list_documents()
        elif args.command == "tree":
            result = app.tree(args.document_id)
        elif args.command == "score":
            criteria = json.loads(args.criteria)
            if not isinstance(criteria, dict):
                raise ValueError("--criteria must be a JSON object")
            result = app.score_document(args.document_id, criteria, args.evidence, args.reviewer,
                                        args.reward_rate, args.threshold, args.reward_cap)
        elif args.command == "balance":
            result = {"account": args.account, "demo_credit_balance": app.credit_balance(args.account)}
        elif args.command == "list-price":
            result = app.create_listing(args.document_id, args.seller, args.price, args.currency)
        elif args.command == "listings":
            result = app.list_open_listings()
        elif args.command == "record-sale":
            result = app.record_sale(args.document_id, args.buyer, args.seller, args.price,
                                     args.currency, args.sold_at)
        elif args.command == "price-check":
            result = app.price_check(args.document_id, args.currency, args.minimum, args.days)
        elif args.command == "price-history":
            result = app.price_history(args.document_id)
        elif args.command == "token-create":
            result = app.create_token_record(args.document_id, args.owner)
        elif args.command == "token-transfer":
            result = app.transfer_token_record(args.document_id, args.from_owner, args.to_owner)
        elif args.command == "token-history":
            result = app.token_history(args.document_id)
        else:
            raise ValueError(f"unknown command: {args.command}")
        emit(result)
        return 0
    except (ValueError, FileNotFoundError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
