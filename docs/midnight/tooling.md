# Midnight developer tooling

As of 2027-01-01.

Use the versions in the official compatibility matrix. The matrix lists the latest tested set. Earlier versions may still run, without a support guarantee.

Source: [Compatibility matrix](https://docs.midnight.network/relnotes/support-matrix).

## Tested versions on ledger 9

These client versions are the same on Mainnet, Preprod, and Preview as of 2026-12-31. They moved to this set on 2026-12-04.

| Component | Version | Notes |
| --- | --- | --- |
| Compact devtools (`compact`) | 0.5.3 | Installs compilers |
| Compact toolchain | 0.37.0 | Language version 0.29.0. Required by Midnight.js 6 |
| Compact runtime | 0.22.0 | npm: `@midnight-ntwrk/compact-runtime` |
| Compact JS | 6.1.0 | npm: `@midnightntwrk/compact-js` |
| Platform JS | 4.0.0 | npm: `@midnightntwrk/platform-js` |
| On-chain runtime | 4.0.2 | npm: `@midnightntwrk/onchain-runtime-v4` |
| Wallet SDK | 2.0.1 | Wallet SDK 1.x cannot transact on ledger 9 |
| Midnight.js | 6.0.0 | Accepts only ledger 9 contracts compiled with toolchain 0.37.0 |
| testkit-js | 6.0.0 | End-to-end tests |
| DApp Connector API | 4.1.0 | Wallet connector |
| Midnight Indexer | 4.4.200 | No re-index from 4.4.101 |
| Proof server | 9.0.2 | Local proving for ledger 9 |

Midnight.js 6 refuses contracts compiled with Compact toolchain 0.36.0 or 0.36.1. Recompile with 0.37.0. A recompile can change a verifier key, so a deployed contract may need its keys replaced before Midnight.js 6 can attach.

Source: [Compatibility matrix](https://docs.midnight.network/relnotes/support-matrix).

## Compact 0.38.0

Compact toolchain 0.38.0 was released in December 2026. It compiles for ledger 9 by default and for ledger 10 with `--feature-ledger-10`. Ledger 10 support is experimental. No public Midnight network runs ledger 10.

Midnight.js 6.0.0 refuses artifacts compiled with 0.38.0. For public networks, stay on the matrix versions: toolchain 0.37.0, Compact runtime 0.22.0, Midnight.js 6.0.0.

The 0.38.0 notes also say users should update to 0.38.0. That advice conflicts with the compatibility matrix and with Midnight.js 6.0.0. Follow the matrix for anything that must run on Mainnet, Preprod, or Preview.

Sources: [Compact toolchain 0.38.0](https://docs.midnight.network/relnotes/compact/toolchain-0.38.0), [Compatibility matrix](https://docs.midnight.network/relnotes/support-matrix).

## Compact

Compact is Midnight's contract language. A contract declares public `ledger` fields, `circuit` entry points, and optional `witness` functions that the TypeScript host fills with private data. Circuit arguments are private by default. A value written to the ledger must pass through `disclose()`.

Install and compile through the Compact devtools, or through mnkit, which pins a compiler version.

Sources: [Create your first Midnight contract](https://docs.midnight.network/getting-started/hello-world), [Compact compiler notes](https://docs.midnight.network/relnotes/compact).

## Midnight.js

Midnight.js is the dApp framework: contract deploy and call, providers, and wallet wiring. Packages for Midnight.js 6 are published under `@midnightntwrk`.

A dApp needs providers for the proof server, the indexer, the wallet, and transaction submission.

Source: [Compatibility matrix](https://docs.midnight.network/relnotes/support-matrix).

## Indexer

The indexer serves GraphQL over Midnight chain data. Wallets and dApps read public contract state and sync progress from it. An indexer older than 4.4.101 does not report DUST capacity correctly after ledger 9. Use 4.4.200.

A contract-action subscription opened without an offset delivers only new actions. Pass an explicit offset, such as height `0`, to replay history.

Source: [Compatibility matrix](https://docs.midnight.network/relnotes/support-matrix).

## Proof server

Every Midnight transaction needs a zero-knowledge proof. Proof inputs include private data, so prove on a local proof server rather than a public one. The usual local URL is `http://localhost:6300`.

Lace requires that local proof server. 1AM can prove in the browser with WASM, and also offers a hosted proving option. See [howto-wallet.md](howto-wallet.md).

Sources: [Build a privacy-preserving leaderboard](https://docs.midnight.network/tutorials/leaderboard/overview), [Community wallets](https://docs.midnight.network/sdks/community/wallets/community-wallets-overview).

## mnkit

mnkit scaffolds a Midnight project: Compact contract, local network, wallet, and tests. See [howto-hello-world.md](howto-hello-world.md).

Source: [Quickstart](https://docs.midnight.network/getting-started/quickstart).

## Community AI tools

- **Compact Lab MCP** (as of 2027-01-01): an MIT-licensed MCP server and CLI for the Compact build loop, with structured compile diagnostics, per-circuit `k`/rows, contract-manifest integrity checks, and cost gates. Listed in the Midnight docs under Community > AI tools as community-maintained and not audited. Sources: [midnight-docs PR #1829](https://github.com/midnightntwrk/midnight-docs/pull/1829), [compact-lab-mcp](https://github.com/Ennyw/compact-lab-mcp).
