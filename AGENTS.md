# AGENTS.md

This repository is a public, agent-first knowledge base for Midnight, Cardano, and related chains. An agent should be able to arrive here, learn how the projects work, and find the public steps for using the networks: concepts, tooling, networks, endpoints, and how-tos.

The knowledge base is maintained by operators who use Cardano mainnet and testnet wallets and Midnight wallets, with NIGHT registered for DUST generation. This repository never records where or how those wallets are stored, and it never records addresses, balances, keys, or transaction hashes from that activity.

## No secrets

The repository is public. Do not add, quote, or reconstruct any of the following:

- private keys, recovery phrases, seed phrases, or wallet files
- signing or verification key files (`*.skey`, `*.xsk`, `*.vkey`)
- API keys, project tokens, passwords, or session cookies
- wallet addresses of any kind, including Cardano payment and stake addresses and Midnight addresses
- transaction hashes from operator activity
- balances or holdings amounts
- local file paths, hostnames, IP addresses, tailnet names, email addresses, or account names

Link the official docs for faucets, explorers, and public contracts. Do not paste addresses.

Before every commit, run:

```bash
gitleaks detect --source . --verbose --redact
python3 scripts/check-no-secrets.py
```

Both checks also run in GitHub Actions on every push and pull request. See `.github/workflows/secret-scan.yml`.

## How to navigate

1. Read this file.
2. Read `llms.txt` for the index of every document.
3. Read the topic docs in the order below.
4. Read the latest file under `daily/` for what changed most recently.
5. Use `docs/sources.md` when a fact needs a primary source, and `docs/glossary.md` for terms.

Facts in topic docs carry an "as of" date and a source link. When a fact changes, update the topic doc in place. The daily log keeps the history.

## Reading order

1. `docs/midnight/overview.md` — what Midnight is and how its ledger is split
2. `docs/midnight/tokenomics.md` — NIGHT and DUST
3. `docs/midnight/networks.md` — Mainnet, Preprod, Preview
4. `docs/midnight/tooling.md` — Compact, Midnight.js, indexer, proof server
5. `docs/midnight/providers.md` — public RPC, indexer, and faucet endpoints
6. `docs/midnight/howto-wallet.md`, `howto-faucet.md`, `howto-register-dust.md`, `howto-hello-world.md`, `howto-leaderboard.md`
7. `docs/midnight/ecosystem.md`
8. `docs/cardano/overview.md`
9. `docs/cardano/networks.md`
10. `docs/cardano/running-a-node.md`
11. `docs/cardano/tooling.md`
12. `docs/cardano/data-providers.md`
13. `docs/cardano/governance.md`
14. `docs/cardano/defi.md`
15. `docs/cardano/taptools.md`
16. `docs/trading/` — market-structure notes only; no advice and no positions
17. `docs/glossary.md` and `docs/sources.md`

## Daily update convention

Each calendar day gets exactly one commit, named:

```text
daily: YYYY-MM-DD
```

That commit must:

1. Add `daily/YYYY/MM/YYYY-MM-DD.md`, using `daily/TEMPLATE.md`.
2. Update any topic doc whose facts changed that day.
3. Leave superseded facts in the daily log. Topic docs always show the current fact, with its new "as of" date and source.

Do not split one day's knowledge-base update across several commits. Do not reuse a daily filename.

The first entry is `daily/2026/12/2026-12-31.md`.

## Writing rules

- Use plain Markdown: short sections, tables for versions and endpoints, fenced blocks for commands.
- Cite an official or reputable source for every factual claim.
- Mark uncertain or secondary claims as such.
- Trading notes describe market structure. They are not advice, and they never include positions or amounts.
- Prefer linking a public endpoint table in official docs over copying credentials or tokens. Public hostnames may be listed. Project tokens may not.
