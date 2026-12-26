import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cbdc_euro import Ledger

ledger = Ledger()
ledger.create_wallet("alice", "Alice", "Local Bank A")
ledger.create_wallet("shop", "Corner Shop", "Local Bank B", "merchant")

print("Fund Alice with EUR 3,500:", ledger.fund_from_bank("alice", 350_000))
print("Alice pays shop EUR 12.99:", ledger.transfer("alice", "shop", 1_299))
for wallet in ledger.wallets.values():
    print(wallet.wallet_id, "balance cents:", wallet.balance_cents,
          "swept to bank cents:", wallet.swept_to_bank_cents)
print("Hash chain valid:", ledger.verify_chain())
