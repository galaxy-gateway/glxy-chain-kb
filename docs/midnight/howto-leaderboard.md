# Official privacy leaderboard tutorial

As of 2026-12-31.

The official Midnight tutorial builds a full-stack dApp: a Compact contract, a TypeScript API, a browser frontend that uses Lace, and a static deployment.

Start here: [Build a privacy-preserving leaderboard dApp](https://docs.midnight.network/tutorials/leaderboard/overview).

## What the dApp does

A player clicks for ten seconds, then submits a score on chain. The player chooses how the entry is named: a custom name, part of a wallet address, or an anonymous generated name. Later the player can prove that an entry is theirs with a zero-knowledge proof, without writing the secret to the ledger.

## What it teaches

- Compact `Map`, `Counter`, and a custom struct
- `disclose()` for values that become public
- Witnesses for private inputs
- Ownership proofs over a hash commitment
- Midnight.js providers in the browser and in Node
- Lace via the DApp Connector API
- Reading public state from the indexer with no wallet

## Prerequisites listed by the tutorial

- Node.js 22 or later
- Compact toolchain matching the compatibility matrix
- Docker, for a local proof server
- Lace
- A Blockfrost project ID for Midnight Preprod, used by the tutorial to read the Preprod indexer

Keep the project ID in a local env file. Do not commit it.

## Wallet setup in the tutorial

1. Install Lace and create a wallet.
2. Set the network to Preprod.
3. Set the proof server to `http://localhost:6300`.
4. Fund the wallet from the Preprod faucet.
5. Generate tDUST.

Reads go to the indexer and need no wallet. Writes go through Lace. Proofs should be generated locally, because proof inputs include private data.

Related pages:

- [The leaderboard contract](https://docs.midnight.network/tutorials/leaderboard/smart-contract)
- [Browser dApp](https://docs.midnight.network/tutorials/leaderboard/browser-dapp)
- [Leaderboard example notes](https://docs.midnight.network/examples/dapps/leaderboard.md)
