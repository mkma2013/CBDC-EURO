# Architecture

## Layer model

| Layer | Role in this simulation | Real-world analogue |
| --- | --- | --- |
| Issuance and settlement | Creates simulated units and records final transfers | Eurosystem |
| Distribution | Opens wallets, links bank accounts, sweeps excess funds | Banks and payment service providers |
| Wallet | Holds a limited retail balance, pays online or offline | User app or card |
| Merchant acceptance | Receives payment and sweeps receipts | Shop, web checkout |
| Audit | Hash-chained log that anyone can verify | Oversight and reconciliation |

## Retail vs wholesale

Retail CBDC is for people and merchants: small payments, privacy, offline use, holding limits.

Wholesale CBDC is for banks and market settlement: large-value, delivery-versus-payment and payment-versus-payment. This repo keeps wholesale as research notes so the retail ledger stays simple and readable.

## Design questions to test in code

1. Holding limit: what happens above the limit? This prototype sweeps the excess to a linked bank account.
2. Offline payments: how do we prevent double spending when devices reconnect?
3. Privacy tiers: which small payments can be more private, and which need checks?
4. Inclusion: how does someone without a smartphone or bank account pay?
5. Cash coexistence: the simulation must never assume cash disappears.

## Non-goals

Real issuance, real identity verification, sanctions screening, production cryptography, and any connection to live payment systems.
