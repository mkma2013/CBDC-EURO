# Contributing: human and AI collaboration

## Roles

- **Maintainer (human):** owns the GitHub repo, decides scope, reviews, merges, and pushes.
- **Contributor (human):** opens issues and pull requests from a fork or branch.
- **AI assistant:** drafts code, tests, and documentation. An AI assistant is not a GitHub collaborator unless it runs through a real account or app that the maintainer has authorized.

## Workflow

1. Open an issue first. Use the AI task template for AI-drafted work.
2. Create a branch: `feat/...`, `fix/...`, `docs/...`, or `ai/...` for AI-drafted changes.
3. Keep pull requests small: one feature or one fix.
4. Add or update tests for every behaviour change.
5. In the pull request description, state what was AI-drafted and what a human checked.
6. A human maintainer reviews and merges. No auto-merge for AI-drafted code.

## Rules

- Never commit secrets, tokens, private keys, or real personal or financial data.
- Never claim official affiliation with a central bank, government, or company.
- Use integer euro cents for money. No floats.
- Label simulations as simulations. No real funds, no real issuance.
- Cite sources for policy claims in docs, with dates, because the digital euro design is still changing.

## Inviting a real collaborator

```bash
gh api -X PUT repos/mkma2013/CBDC-EURO/collaborators/USERNAME \
  -f permission=push \
  --jq '.html_url'
```

Replace `USERNAME` with a real GitHub username. The invitee must accept the invitation before pushing.
