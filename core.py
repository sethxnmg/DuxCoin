from __future__ import annotations

import hashlib
import json
import sqlite3
import statistics
import uuid
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any


RUBRIC_VERSION = "w3rk-demo-1"
PRICE_METHOD_VERSION = "comparable-median-1"
WEIGHTS = {
    "usability": 0.20,
    "completeness": 0.15,
    "safety_evidence": 0.20,
    "productivity": 0.15,
    "reusability": 0.15,
    "network_contribution": 0.15,
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def file_sha256(path: str | Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


class Deltacoin:
    """A local SQLite prototype. Tokens and credits here are simulated records."""

    def __init__(self, db_path: str | Path):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        con = sqlite3.connect(self.db_path)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys = ON")
        return con

    def _init_db(self) -> None:
        with self._connect() as con:
            con.executescript("""
            CREATE TABLE IF NOT EXISTS documents (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                category TEXT NOT NULL,
                version TEXT NOT NULL,
                file_path TEXT NOT NULL,
                sha256 TEXT NOT NULL,
                license_id TEXT NOT NULL,
                submitter TEXT NOT NULL,
                parent_id TEXT REFERENCES documents(id),
                created_at TEXT NOT NULL,
                visibility TEXT NOT NULL DEFAULT 'public',
                status TEXT NOT NULL DEFAULT 'registered'
            );
            CREATE TABLE IF NOT EXISTS reviews (
                id TEXT PRIMARY KEY,
                document_id TEXT NOT NULL REFERENCES documents(id),
                rubric_version TEXT NOT NULL,
                score REAL NOT NULL,
                criteria_json TEXT NOT NULL,
                evidence TEXT NOT NULL,
                reviewer TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS credits (
                id TEXT PRIMARY KEY,
                account TEXT NOT NULL,
                amount REAL NOT NULL,
                reason TEXT NOT NULL,
                source_id TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS listings (
                id TEXT PRIMARY KEY,
                document_id TEXT NOT NULL REFERENCES documents(id),
                seller TEXT NOT NULL,
                price REAL NOT NULL CHECK(price >= 0),
                currency TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'open',
                created_at TEXT NOT NULL,
                closed_at TEXT
            );
            CREATE TABLE IF NOT EXISTS sales (
                id TEXT PRIMARY KEY,
                document_id TEXT NOT NULL REFERENCES documents(id),
                buyer TEXT NOT NULL,
                seller TEXT NOT NULL,
                price REAL NOT NULL CHECK(price >= 0),
                currency TEXT NOT NULL,
                sold_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS tokens (
                id TEXT PRIMARY KEY,
                document_id TEXT NOT NULL UNIQUE REFERENCES documents(id),
                owner TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS token_events (
                id TEXT PRIMARY KEY,
                token_id TEXT NOT NULL REFERENCES tokens(id),
                from_owner TEXT,
                to_owner TEXT NOT NULL,
                event TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS price_checks (
                id TEXT PRIMARY KEY,
                document_id TEXT NOT NULL REFERENCES documents(id),
                method_version TEXT NOT NULL,
                result_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE INDEX IF NOT EXISTS idx_docs_category_license ON documents(category, license_id);
            CREATE INDEX IF NOT EXISTS idx_sales_document_currency ON sales(document_id, currency);
            """)

    @staticmethod
    def _doc(row: sqlite3.Row | None) -> dict[str, Any] | None:
        return dict(row) if row else None

    def register_document(
        self, file_path: str | Path, title: str, category: str, license_id: str,
        submitter: str, version: str = "1.0", parent_id: str | None = None,
        visibility: str = "public",
    ) -> dict[str, Any]:
        path = Path(file_path).expanduser().resolve()
        if not path.is_file():
            raise FileNotFoundError(path)
        if visibility not in {"public", "restricted", "private"}:
            raise ValueError("visibility must be public, restricted, or private")
        with path.open("rb") as stream:
            header = stream.read(1024)
        if b"%PDF-" not in header:
            raise ValueError("file does not appear to be a PDF (missing %PDF- header in first 1024 bytes)")
        digest = file_sha256(path)
        doc_id = "doc_" + uuid.uuid4().hex[:16]
        with self._connect() as con:
            if parent_id and not con.execute("SELECT 1 FROM documents WHERE id=?", (parent_id,)).fetchone():
                raise ValueError(f"unknown parent document: {parent_id}")
            con.execute(
                "INSERT INTO documents VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                (doc_id, title, category, version, str(path), digest, license_id,
                 submitter, parent_id, utc_now(), visibility, "registered"),
            )
            row = con.execute("SELECT * FROM documents WHERE id=?", (doc_id,)).fetchone()
        return self._doc(row) or {}

    def get_document(self, doc_id: str) -> dict[str, Any]:
        with self._connect() as con:
            row = con.execute("SELECT * FROM documents WHERE id=?", (doc_id,)).fetchone()
        if not row:
            raise ValueError(f"unknown document: {doc_id}")
        return dict(row)

    def list_documents(self) -> list[dict[str, Any]]:
        with self._connect() as con:
            rows = con.execute("SELECT * FROM documents ORDER BY created_at DESC").fetchall()
        return [dict(row) for row in rows]

    def verify_document(self, doc_id: str) -> dict[str, Any]:
        doc = self.get_document(doc_id)
        path = Path(doc["file_path"])
        exists = path.is_file()
        actual = file_sha256(path) if exists else None
        return {
            "document_id": doc_id,
            "path_exists": exists,
            "registered_sha256": doc["sha256"],
            "current_sha256": actual,
            "matches": bool(exists and actual == doc["sha256"]),
        }

    def tree(self, doc_id: str) -> dict[str, Any]:
        self.get_document(doc_id)
        with self._connect() as con:
            docs = [dict(r) for r in con.execute("SELECT * FROM documents ORDER BY created_at").fetchall()]
        by_id = {d["id"]: d for d in docs}
        root = doc_id
        seen: set[str] = set()
        while by_id[root]["parent_id"]:
            if root in seen:
                raise RuntimeError("cycle in parent links")
            seen.add(root)
            root = by_id[root]["parent_id"]
        children: dict[str, list[str]] = {}
        for d in docs:
            if d["parent_id"]:
                children.setdefault(d["parent_id"], []).append(d["id"])

        def build(node: str) -> dict[str, Any]:
            d = by_id[node]
            return {
                "id": node, "title": d["title"], "version": d["version"],
                "sha256": d["sha256"], "parent_id": d["parent_id"],
                "children": [build(cid) for cid in children.get(node, [])],
            }
        return build(root)

    def score_document(self, doc_id: str, criteria: dict[str, float], evidence: str, reviewer: str,
                       reward_rate: float = 0.10, reward_threshold: float = 70.0,
                       reward_cap: float = 20.0) -> dict[str, Any]:
        self.get_document(doc_id)
        if set(criteria) != set(WEIGHTS):
            missing, extra = sorted(set(WEIGHTS)-set(criteria)), sorted(set(criteria)-set(WEIGHTS))
            raise ValueError(f"criteria must contain exactly all rubric fields; missing={missing}, extra={extra}")
        for name, value in criteria.items():
            if not isinstance(value, (int, float)) or not 0 <= value <= 100:
                raise ValueError(f"{name} must be a number from 0 to 100")
        if not evidence.strip():
            raise ValueError("evidence is required")
        score = round(sum(criteria[k] * WEIGHTS[k] for k in WEIGHTS), 2)
        review_id = "review_" + uuid.uuid4().hex[:16]
        if reward_rate < 0 or reward_cap < 0:
            raise ValueError("reward rate and cap must be non-negative")
        reward = min(round(score * reward_rate, 2), reward_cap) if score >= reward_threshold else 0.0
        now = utc_now()
        with self._connect() as con:
            con.execute("INSERT INTO reviews VALUES (?,?,?,?,?,?,?,?)", (
                review_id, doc_id, RUBRIC_VERSION, score, json.dumps(criteria, sort_keys=True), evidence, reviewer, now
            ))
            if reward:
                con.execute("INSERT INTO credits VALUES (?,?,?,?,?,?)", (
                    "credit_" + uuid.uuid4().hex[:16], reviewer, reward,
                    f"prototype W3rk reward ({RUBRIC_VERSION})", review_id, now
                ))
        return {
            "review_id": review_id, "document_id": doc_id,
            "rubric_version": RUBRIC_VERSION, "weights": WEIGHTS,
            "criteria": criteria, "score": score,
            "demo_reward_credits": reward,
            "reward_cap_per_review": reward_cap,
            "notice": "Demo credits only; not a blockchain token, payment, or proof of objective value.",
        }

    def latest_review(self, doc_id: str) -> dict[str, Any] | None:
        with self._connect() as con:
            row = con.execute("SELECT * FROM reviews WHERE document_id=? ORDER BY created_at DESC LIMIT 1", (doc_id,)).fetchone()
        if not row:
            return None
        result = dict(row)
        result["criteria"] = json.loads(result.pop("criteria_json"))
        return result

    def credit_balance(self, account: str) -> float:
        with self._connect() as con:
            row = con.execute("SELECT COALESCE(SUM(amount),0) AS bal FROM credits WHERE account=?", (account,)).fetchone()
        return float(row["bal"])

    def create_listing(self, doc_id: str, seller: str, price: float, currency: str = "USD") -> dict[str, Any]:
        self.get_document(doc_id)
        if price < 0:
            raise ValueError("price must be non-negative")
        listing_id = "listing_" + uuid.uuid4().hex[:16]
        with self._connect() as con:
            con.execute("INSERT INTO listings VALUES (?,?,?,?,?,'open',?,NULL)",
                        (listing_id, doc_id, seller, price, currency.upper(), utc_now()))
            row = con.execute("SELECT * FROM listings WHERE id=?", (listing_id,)).fetchone()
        return dict(row)

    def list_open_listings(self) -> list[dict[str, Any]]:
        with self._connect() as con:
            rows = con.execute("""SELECT l.*, d.title, d.category, d.version, d.sha256, d.license_id
                                  FROM listings l JOIN documents d ON d.id=l.document_id
                                  WHERE l.status='open' ORDER BY l.created_at DESC""").fetchall()
        return [dict(row) for row in rows]

    def record_sale(self, doc_id: str, buyer: str, seller: str, price: float,
                    currency: str = "USD", sold_at: str | None = None) -> dict[str, Any]:
        self.get_document(doc_id)
        if price < 0:
            raise ValueError("price must be non-negative")
        sale_id = "sale_" + uuid.uuid4().hex[:16]
        at = sold_at or utc_now()
        with self._connect() as con:
            con.execute("INSERT INTO sales VALUES (?,?,?,?,?,?,?)",
                        (sale_id, doc_id, buyer, seller, price, currency.upper(), at))
        return {"id": sale_id, "document_id": doc_id, "buyer": buyer, "seller": seller,
                "price": price, "currency": currency.upper(), "sold_at": at}

    def price_check(self, doc_id: str, currency: str = "USD", min_comparables: int = 3,
                    lookback_days: int = 365) -> dict[str, Any]:
        if min_comparables < 1:
            raise ValueError("min_comparables must be at least 1")
        if lookback_days < 1:
            raise ValueError("lookback_days must be at least 1")
        target = self.get_document(doc_id)
        cutoff = (datetime.now(timezone.utc) - timedelta(days=lookback_days)).isoformat(timespec="seconds")
        with self._connect() as con:
            rows = con.execute("""SELECT s.*, d.title AS comparable_title, d.category, d.license_id
                                  FROM sales s JOIN documents d ON d.id=s.document_id
                                  WHERE d.category=? AND d.license_id=? AND s.currency=?
                                  AND s.sold_at>=? AND s.document_id<>?
                                  ORDER BY s.sold_at DESC""",
                               (target["category"], target["license_id"], currency.upper(), cutoff, doc_id)).fetchall()
        comps = [dict(r) for r in rows]
        values = [float(c["price"]) for c in comps]
        if len(values) < min_comparables:
            result: dict[str, Any] = {
                "document_id": doc_id, "version": target["version"], "sha256": target["sha256"],
                "status": "insufficient_transaction_data", "estimate": None, "range": None,
                "currency": currency.upper(), "comparable_count": len(values),
                "minimum_required": min_comparables, "lookback_days": lookback_days,
                "method_version": PRICE_METHOD_VERSION,
                "comparables": [{"sale_id": c["id"], "title": c["comparable_title"], "price": c["price"],
                                 "sold_at": c["sold_at"]} for c in comps],
                "caveat": "No precise estimate is shown when the minimum comparable-sale count is not met.",
            }
        else:
            values.sort()
            median = float(statistics.median(values))
            result = {
                "document_id": doc_id, "version": target["version"], "sha256": target["sha256"],
                "status": "reference_only", "estimate": round(median, 2),
                "range": {"low": round(float(statistics.quantiles(values, n=4, method="inclusive")[0]), 2),
                          "high": round(float(statistics.quantiles(values, n=4, method="inclusive")[2]), 2)} if len(values) >= 4 else {"low": round(min(values), 2), "high": round(max(values), 2)},
                "currency": currency.upper(), "comparable_count": len(values),
                "confidence": "moderate" if len(values) < 5 else "higher (relative only; not a statistical guarantee)",
                "lookback_days": lookback_days, "method_version": PRICE_METHOD_VERSION,
                "comparables": [{"sale_id": c["id"], "title": c["comparable_title"], "price": c["price"],
                                 "sold_at": c["sold_at"]} for c in comps],
                "caveat": "Reference based on same category, exact license ID, currency, and recent completed sales; not an appraisal or guaranteed sale price.",
            }
        check_id = "price_" + uuid.uuid4().hex[:16]
        with self._connect() as con:
            con.execute("INSERT INTO price_checks VALUES (?,?,?,?,?)",
                        (check_id, doc_id, PRICE_METHOD_VERSION, json.dumps(result, sort_keys=True), utc_now()))
        result["price_check_id"] = check_id
        return result

    def price_history(self, doc_id: str) -> list[dict[str, Any]]:
        self.get_document(doc_id)
        with self._connect() as con:
            rows = con.execute(
                "SELECT * FROM price_checks WHERE document_id=? ORDER BY created_at DESC",
                (doc_id,),
            ).fetchall()
        history = []
        for row in rows:
            result = json.loads(row["result_json"])
            result["price_check_id"] = row["id"]
            result["created_at"] = row["created_at"]
            history.append(result)
        return history

    def create_token_record(self, doc_id: str, owner: str) -> dict[str, Any]:
        self.get_document(doc_id)
        token_id = "token_" + uuid.uuid4().hex[:16]
        now = utc_now()
        with self._connect() as con:
            try:
                con.execute("INSERT INTO tokens VALUES (?,?,?,?)", (token_id, doc_id, owner, now))
                con.execute("INSERT INTO token_events VALUES (?,?,?,?,?,?)",
                            ("event_" + uuid.uuid4().hex[:16], token_id, None, owner, "created", now))
            except sqlite3.IntegrityError as exc:
                raise ValueError("a prototype token record already exists for this document") from exc
        return {"token_id": token_id, "document_id": doc_id, "owner": owner,
                "notice": "Internal prototype record only; not an on-chain token."}

    def transfer_token_record(self, doc_id: str, from_owner: str, to_owner: str) -> dict[str, Any]:
        now = utc_now()
        with self._connect() as con:
            row = con.execute("SELECT * FROM tokens WHERE document_id=?", (doc_id,)).fetchone()
            if not row:
                raise ValueError("no prototype token record for this document; create one first")
            if row["owner"] != from_owner:
                raise ValueError("from_owner does not match the current recorded owner")
            con.execute("UPDATE tokens SET owner=? WHERE id=?", (to_owner, row["id"]))
            con.execute("INSERT INTO token_events VALUES (?,?,?,?,?,?)",
                        ("event_" + uuid.uuid4().hex[:16], row["id"], from_owner, to_owner, "transferred", now))
        return {"token_id": row["id"], "document_id": doc_id, "from": from_owner, "to": to_owner,
                "recorded_at": now, "notice": "Simulated transfer in local SQLite; no blockchain transaction occurred."}

    def token_history(self, doc_id: str) -> list[dict[str, Any]]:
        with self._connect() as con:
            token = con.execute("SELECT id FROM tokens WHERE document_id=?", (doc_id,)).fetchone()
            if not token:
                return []
            rows = con.execute("SELECT * FROM token_events WHERE token_id=? ORDER BY created_at", (token["id"],)).fetchall()
        return [dict(r) for r in rows]
