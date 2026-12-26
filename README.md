# cbdc-euro

Repository: https://github.com/mkma2013/CBDC-EURO

An educational, open-source simulation of a retail digital euro wallet and ledger, built through human and AI collaboration.

> **Not official.** This project is not affiliated with the European Central Bank, the Eurosystem, the European Union, or Meta. It does not issue money, hold real funds, or connect to any central bank system. All balances are simulated.

## Why this exists

The digital euro debate is about more than technology: payment sovereignty, privacy, offline use, holding limits, merchant fees, inclusion, and keeping cash available. This repo turns those design questions into small, testable code so contributors can inspect the trade-offs instead of only arguing about them.

## What is simulated

- Retail wallets distributed through intermediaries, not directly by a central bank
- A configurable holding limit, with excess funds swept back to a linked bank account
- Merchant wallets that sweep receipts instead of storing a balance
- Instant wallet-to-wallet transfers in euro cents, never floats
- A hash-chained transaction log for auditability
- A clear separation between retail CBDC simulation and wholesale settlement research

## Quick start

```bash
python -m unittest discover -s tests -v
python examples/demo.py
```

No dependencies. Python 3.10 or newer.

## Collaboration model

Humans own the repo, review every change, and push to GitHub. AI assistants help draft issues, code, tests, and docs in chat or in an agent tool. See `CONTRIBUTING.md` and `AGENTS.md`.

## Roadmap

See `docs/ROADMAP.md`. First contributions: offline payment vouchers, privacy-tier rules, ISO 20022 message examples, and a small web UI.

## License

MIT. See `LICENSE`.
