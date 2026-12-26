import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cbdc_euro import Ledger, InsufficientFunds


class LedgerTest(unittest.TestCase):
    def setUp(self):
        self.ledger = Ledger(holding_limit_cents=300_000)
        self.ledger.create_wallet("alice", "Alice", "Local Bank A")
        self.ledger.create_wallet("bob", "Bob", "Local Bank B")
        self.ledger.create_wallet("shop", "Corner Shop", "Local Bank A", "merchant")

    def test_fund_and_transfer(self):
        self.ledger.fund_from_bank("alice", 10_000)
        self.ledger.transfer("alice", "bob", 2_500)
        self.assertEqual(self.ledger.wallets["alice"].balance_cents, 7_500)
        self.assertEqual(self.ledger.wallets["bob"].balance_cents, 2_500)

    def test_holding_limit_sweeps_excess(self):
        credited, swept = self.ledger.fund_from_bank("alice", 350_000)
        self.assertEqual(credited, 300_000)
        self.assertEqual(swept, 50_000)
        self.assertEqual(self.ledger.wallets["alice"].swept_to_bank_cents, 50_000)

    def test_merchant_sweeps_receipts(self):
        self.ledger.fund_from_bank("alice", 10_000)
        credited, swept = self.ledger.transfer("alice", "shop", 1_299)
        self.assertEqual(credited, 0)
        self.assertEqual(swept, 1_299)
        self.assertEqual(self.ledger.wallets["shop"].balance_cents, 0)

    def test_insufficient_funds(self):
        with self.assertRaises(InsufficientFunds):
            self.ledger.transfer("alice", "bob", 1)

    def test_hash_chain(self):
        self.ledger.fund_from_bank("alice", 10_000)
        self.ledger.transfer("alice", "bob", 100)
        self.assertTrue(self.ledger.verify_chain())


if __name__ == "__main__":
    unittest.main()
