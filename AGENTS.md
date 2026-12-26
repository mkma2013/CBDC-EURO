# AGENTS.md

Instructions for AI coding agents working on cbdc-euro.

## Project rules

- Educational simulation only. Not affiliated with the ECB, Eurosystem, EU, or Meta.
- Money is integer euro cents. Never use floats for balances.
- Keep the core dependency-free Python in `src/cbdc_euro/`.
- Add tests in `tests/` for every behaviour change.
- Do not add network calls, real payment rails, or real identity data.
- Policy parameters such as holding limits must be configurable and documented as examples, not law.

## Architecture guardrails

- Retail track: wallets, intermediaries, holding limits, offline payments, privacy tiers.
- Wholesale track: research notes only for now, in `docs/`. Do not mix wholesale settlement into the retail ledger.
- Central bank layer issues and settles in the model. Intermediaries distribute wallets and handle customer relationships.

## Before finishing a task

```bash
python -m unittest discover -s tests -v
python examples/demo.py
```

Summarize changed files, tests run, and any policy assumptions you made.
