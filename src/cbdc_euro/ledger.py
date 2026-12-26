"""A tiny retail CBDC ledger simulation.

Money is stored as integer euro cents. Holding limits and sweep behaviour
are configurable examples for discussion, not statements of law.
"""

from __future__ import annotations

import hashlib
import time
from dataclasses import dataclass, field


class WalletNotFound(Exception):
    pass


class InsufficientFunds(Exception):
    pass


@dataclass
class Wallet:
    wallet_id: str
    owner_label: str
    intermediary: str
    wallet_type: str = "retail"  # retail or merchant
    balance_cents: int = 0
    swept_to_bank_cents: int = 0


@dataclass
class Transaction:
    tx_id: int
    sender: str
    receiver: str
    amount_cents: int
    kind: str
    timestamp: float
    prev_hash: str
    tx_hash: str


@dataclass
class Ledger:
    # Example only: EUR 3,000. Real parameters are a policy decision.
    holding_limit_cents: int = 300_000
    wallets: dict[str, Wallet] = field(default_factory=dict)
    transactions: list[Transaction] = field(default_factory=list)

    def create_wallet(self, wallet_id, owner_label, intermediary, wallet_type="retail"):
        if wallet_id in self.wallets:
            raise ValueError(f"wallet already exists: {wallet_id}")
        if wallet_type not in {"retail", "merchant"}:
            raise ValueError("wallet_type must be retail or merchant")
        wallet = Wallet(wallet_id, owner_label, intermediary, wallet_type)
        self.wallets[wallet_id] = wallet
        return wallet

    def _wallet(self, wallet_id):
        try:
            return self.wallets[wallet_id]
        except KeyError:
            raise WalletNotFound(wallet_id) from None

    def _limit_for(self, wallet):
        return 0 if wallet.wallet_type == "merchant" else self.holding_limit_cents

    def _record(self, sender, receiver, amount_cents, kind):
        prev_hash = self.transactions[-1].tx_hash if self.transactions else "GENESIS"
        timestamp = time.time()
        payload = f"{prev_hash}|{sender}|{receiver}|{amount_cents}|{kind}|{timestamp}"
        tx_hash = hashlib.sha256(payload.encode()).hexdigest()
        tx = Transaction(
            tx_id=len(self.transactions) + 1,
            sender=sender,
            receiver=receiver,
            amount_cents=amount_cents,
            kind=kind,
            timestamp=timestamp,
            prev_hash=prev_hash,
            tx_hash=tx_hash,
        )
        self.transactions.append(tx)
        return tx

    def _credit_with_sweep(self, wallet, amount_cents):
        """Credit a wallet up to its limit. Sweep the excess to its bank account."""
        room = max(self._limit_for(wallet) - wallet.balance_cents, 0)
        credited = min(room, amount_cents)
        swept = amount_cents - credited
        wallet.balance_cents += credited
        wallet.swept_to_bank_cents += swept
        return credited, swept

    def fund_from_bank(self, wallet_id, amount_cents):
        """Simulated on-ramp through an intermediary. Returns (credited, swept)."""
        if amount_cents <= 0:
            raise ValueError("amount must be positive")
        wallet = self._wallet(wallet_id)
        result = self._credit_with_sweep(wallet, amount_cents)
        self._record("BANK_ACCOUNT", wallet_id, amount_cents, "fund")
        return result

    def transfer(self, sender_id, receiver_id, amount_cents):
        """Transfer between wallets. Returns (credited, swept) for the receiver."""
        if amount_cents <= 0:
            raise ValueError("amount must be positive")
        sender = self._wallet(sender_id)
        receiver = self._wallet(receiver_id)
        if sender.balance_cents < amount_cents:
            raise InsufficientFunds(sender_id)
        sender.balance_cents -= amount_cents
        result = self._credit_with_sweep(receiver, amount_cents)
        self._record(sender_id, receiver_id, amount_cents, "transfer")
        return result

    def verify_chain(self):
        prev_hash = "GENESIS"
        for tx in self.transactions:
            if tx.prev_hash != prev_hash:
                return False
            prev_hash = tx.tx_hash
        return True
