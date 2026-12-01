import tempfile
import unittest
from pathlib import Path

from deltacoin.core import Deltacoin, WEIGHTS


MINIMAL_PDF = b"%PDF-1.4\n1 0 obj<<>>endobj\n%%EOF\n"


class DeltacoinPrototypeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.app = Deltacoin(self.root / "test.sqlite3")

    def tearDown(self):
        self.temp.cleanup()

    def pdf(self, name: str, extra: bytes = b"") -> Path:
        path = self.root / name
        path.write_bytes(MINIMAL_PDF + extra)
        return path

    def register(self, name: str, title: str = "Spec", category: str = "mechanical",
                 license_id: str = "license-v1", parent_id: str | None = None):
        return self.app.register_document(
            self.pdf(name, name.encode()), title, category, license_id,
            submitter="test-user", parent_id=parent_id,
        )

    def test_register_verify_and_detect_tamper(self):
        doc = self.register("one.pdf")
        self.assertTrue(self.app.verify_document(doc["id"])["matches"])
        Path(doc["file_path"]).write_bytes(MINIMAL_PDF + b"changed")
        self.assertFalse(self.app.verify_document(doc["id"])["matches"])

    def test_reject_non_pdf(self):
        path = self.root / "not.pdf"
        path.write_text("not a PDF")
        with self.assertRaisesRegex(ValueError, "does not appear to be a PDF"):
            self.app.register_document(path, "Bad", "misc", "license", "u")

    def test_version_tree_links_child_to_root(self):
        root = self.register("root.pdf", title="Root")
        child = self.register("child.pdf", title="Child", parent_id=root["id"])
        tree = self.app.tree(child["id"])
        self.assertEqual(tree["id"], root["id"])
        self.assertEqual(tree["children"][0]["id"], child["id"])

    def test_score_and_per_review_reward_cap(self):
        doc = self.register("scored.pdf")
        criteria = {key: 100 for key in WEIGHTS}
        result = self.app.score_document(doc["id"], criteria, "test evidence", "reviewer",
                                         reward_rate=1.0, reward_threshold=70, reward_cap=7)
        self.assertEqual(result["score"], 100)
        self.assertEqual(result["demo_reward_credits"], 7)
        self.assertEqual(self.app.credit_balance("reviewer"), 7)
        self.assertEqual(self.app.latest_review(doc["id"])["rubric_version"], "w3rk-demo-1")

    def test_price_check_requires_minimum_comparables_then_returns_median(self):
        target = self.register("target.pdf")
        comps = [self.register(f"comp-{i}.pdf", title=f"Comp {i}") for i in range(3)]
        self.app.record_sale(comps[0]["id"], "buyer-1", "seller-1", 80)
        self.app.record_sale(comps[1]["id"], "buyer-2", "seller-2", 100)
        low_data = self.app.price_check(target["id"])
        self.assertEqual(low_data["status"], "insufficient_transaction_data")
        self.app.record_sale(comps[2]["id"], "buyer-3", "seller-3", 140)
        result = self.app.price_check(target["id"])
        self.assertEqual(result["status"], "reference_only")
        self.assertEqual(result["estimate"], 100)
        self.assertEqual(result["comparable_count"], 3)
        self.assertEqual(len(self.app.price_history(target["id"])), 2)
        with self.assertRaisesRegex(ValueError, "at least 1"):
            self.app.price_check(target["id"], min_comparables=0)

    def test_listing_is_not_counted_as_completed_sale(self):
        doc = self.register("listed.pdf")
        self.app.create_listing(doc["id"], "seller", 500)
        result = self.app.price_check(doc["id"])
        self.assertEqual(result["status"], "insufficient_transaction_data")
        self.assertEqual(result["comparable_count"], 0)
        self.assertEqual(len(self.app.list_open_listings()), 1)

    def test_simulated_token_requires_current_owner(self):
        doc = self.register("token.pdf")
        created = self.app.create_token_record(doc["id"], "alice")
        self.assertIn("not an on-chain", created["notice"])
        with self.assertRaisesRegex(ValueError, "does not match"):
            self.app.transfer_token_record(doc["id"], "mallory", "bob")
        self.app.transfer_token_record(doc["id"], "alice", "bob")
        history = self.app.token_history(doc["id"])
        self.assertEqual([event["event"] for event in history], ["created", "transferred"])


if __name__ == "__main__":
    unittest.main()
