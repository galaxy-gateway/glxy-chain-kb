# Midnight providers and endpoints

As of 2026-12-31.

Public hostnames below are copied from the official environment reference. Do not put project tokens in this repository. Preprod and Mainnet RPC and indexer requests need a Blockfrost Midnight project token for that network. A Preprod token does not work on Mainnet.

Source: [Environments and endpoints](https://docs.midnight.network/relnotes/network).

## Preview

Preview endpoints stayed the same after the 2026-11-07 relaunch. Preview RPC and indexer do not use Blockfrost.

| Service | URL |
| --- | --- |
| Node RPC | `https://rpc.preview.midnight.network` |
| Indexer GraphQL | `https://indexer.preview.midnight.network/api/v4/graphql` |
| Faucet | `https://midnight-tmnight-preview.nethermind.dev/` |
| Explorer | `https://preview.midnightexplorer.com/` |
| Explorer | `https://midnight-preview.subscan.io/` |
| Explorer | `https://explorer.1am.xyz/?network=preview` |

## Preprod

As of 2026-12-30, Midnight docs still list Blockfrost as the Preprod RPC and indexer provider. The Cardano Blockfrost Preprod API closed on 2026-12-30. Those are different products. Re-check the Midnight environment reference before relying on the Midnight Preprod Blockfrost hosts.

| Service | URL |
| --- | --- |
| Node RPC | `https://rpc.midnight-preprod.blockfrost.io` |
| Node RPC WebSocket | `wss://rpc.midnight-preprod.blockfrost.io` |
| Indexer | `https://midnight-preprod.blockfrost.io/api/v0` |
| Indexer WebSocket | `wss://midnight-preprod.blockfrost.io/api/v0/ws` |
| Faucet | `https://midnight-tmnight-preprod.nethermind.dev/` |
| Explorer | `https://preprod.midnightexplorer.com/` |
| Explorer | `https://midnight-preprod.subscan.io/` |
| Explorer | `https://explorer.1am.xyz/?network=preprod` |

Append the project token as a query parameter, following the Blockfrost Midnight docs. Never commit the token.

## Mainnet

Midnight-hosted Mainnet RPC and indexer hostnames were retired in October and November 2026. Blockfrost is the public Mainnet provider listed in the docs.

| Service | URL |
| --- | --- |
| Node RPC | `https://rpc.midnight-mainnet.blockfrost.io` |
| Node RPC WebSocket | `wss://rpc.midnight-mainnet.blockfrost.io` |
| Indexer | `https://midnight-mainnet.blockfrost.io/api/v0` |
| Indexer WebSocket | `wss://midnight-mainnet.blockfrost.io/api/v0/ws` |
| Explorer | `https://midnightexplorer.com/` |
| Explorer | `https://midnight.subscan.io/` |
| Explorer | `https://explorer.1am.xyz` |
| cNIGHT DUST registration dApp | `https://midnight-dust-mainnet.nethermind.io/` |

Cardano Blockfrost Mainnet is scheduled to close on 2027-01-31. Midnight Mainnet Blockfrost hosts are a separate Midnight product listing. Re-check both notices before that date.

Sources: [Environments and endpoints](https://docs.midnight.network/relnotes/network), [Blockfrost shutdown notice](https://blog.blockfrost.io/blockfrost-is-shutting-down/).

## Local proof server

| Service | URL |
| --- | --- |
| Proof server | `http://localhost:6300` |

Source: [Leaderboard tutorial](https://docs.midnight.network/tutorials/leaderboard/overview).
