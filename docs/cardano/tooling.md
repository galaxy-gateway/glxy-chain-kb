# Cardano tooling

As of 2026-12-31.

Versions below are the ones current public sources named on that date. Check the release pages before installing.

## Node and CLI

| Tool | Version | Use |
| --- | --- | --- |
| cardano-node | 11.2.4 on Mainnet and Preprod; 12.0.1 on Preview | Follow the chain |
| cardano-cli | Ships with the node release | Build, sign, and submit transactions; query the node |

`cardano-cli` talks to a local node socket. It does not replace a wallet UI. Keep signing keys off any machine that does not need them, and never commit key files.

Sources: [cardano-node releases](https://github.com/IntersectMBO/cardano-node/releases), [Cardano Developer Portal](https://developers.cardano.org/docs/operators/node/installing-cardano-node/).

## Indexers and query layers

| Tool | Role |
| --- | --- |
| cardano-db-sync 13.9.0.1 | Follows a node on protocol version 11 and writes PostgreSQL. Pair with node 11.2.4 |
| cardano-db-sync preview-12 | Pre-release for Preview Dijkstra. Pair with node 12.0.1. Not for Mainnet |
| Ogmios | Lightweight bridge from the node socket to JSON-RPC and WebSocket |
| Kupo | Chain indexer aimed at dApps that need UTXO lookups |
| Yaci | Cardano indexer and developer store, including a local devnet distribution |
| Oura | Event pipeline that tails the chain and emits filtered events |

Sources: [db-sync 13.9.0.1](https://github.com/IntersectMBO/cardano-db-sync/releases/tag/13.9.0.1), [db-sync preview-12](https://github.com/IntersectMBO/cardano-db-sync/releases/tag/preview-12), [Cardano Developer Portal](https://developers.cardano.org/).

## Contract languages and SDKs

| Tool | Role |
| --- | --- |
| Aiken | Smart-contract language that compiles to Plutus Core |
| Mesh | TypeScript SDK for transactions, wallets, and dApps |
| Lucid Evolution | TypeScript library for building Cardano transactions |

These tools still need a way to read chain state and submit transactions: a local node, Ogmios, or a hosted provider. See [data-providers.md](data-providers.md).

## Hosted APIs

Blockfrost's Cardano API is shutting down. See [data-providers.md](data-providers.md). Do not start a new Cardano integration on Blockfrost.
