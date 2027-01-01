# Midnight networks

As of 2026-12-31.

Midnight runs one production network and three development environments. A dApp moves between them by changing configuration.

| Network ID | Role | Ledger | Faucet |
| --- | --- | --- | --- |
| `undeployed` | Local Docker network | Matches the local images | None; genesis wallet is pre-funded |
| `preview` | Public test network for early development | 9 | Yes, tNIGHT |
| `preprod` | Public test network for final validation | 9 | Yes, tNIGHT |
| `mainnet` | Production | 9 | None |

All three public networks run ledger 9 as of 2026-12-31.

Sources: [Networks and environments](https://docs.midnight.network/guides/networks-and-environments), [Compatibility matrix](https://docs.midnight.network/relnotes/support-matrix).

## Ledger 9 dates

| Network | What happened | Date |
| --- | --- | --- |
| Mainnet | In-place upgrade from ledger 8 to ledger 9 | 2026-11-06 |
| Preview | Relaunched as a new chain on ledger 9; ledger 8 history was not kept | 2026-11-07 |
| Preprod | In-place upgrade to ledger 9 | 2026-11-09 |

Preview kept the network ID `preview` and the same public endpoints. Contracts, balances, and transactions from the old Preview chain are gone. Preprod kept its history, contracts, and balances.

Source: [Ledger 9 upgrade](https://docs.midnight.network/relnotes/ledger-9).

## Node versions

| Network | Midnight node | Runtime spec |
| --- | --- | --- |
| Mainnet | 2.1.300 | 2001300 |
| Preprod | 2.1.300 | 2001300 |
| Preview | 2.2.0-rc.1 (pre-release) | 2001100 |

Preview's pre-release node prepares for Cardano's Dijkstra hard fork. Cardano Preview, which Midnight Preview follows, entered Dijkstra on 2026-12-28. Do not run the Preview pre-release node on Mainnet.

Source: [Compatibility matrix](https://docs.midnight.network/relnotes/support-matrix).

## Mainnet status

Last checked by Midnight docs on 2026-12-29, still the published status on 2026-12-31:

- Genesis block: 2026-03-17 03:17 UTC. Launch announced 2026-03-29.
- Block production: Federated Node Operators only. Cardano stake-pool registration is not open.
- Cardano-to-Midnight bridge: shipped with ledger 9, not enabled. Governance must turn it on. cNIGHT can still generate DUST.

Source: [Networks and environments](https://docs.midnight.network/guides/networks-and-environments).

## Which network to use

| Task | Network |
| --- | --- |
| Iterate on a contract, tests, CI | `undeployed` |
| Shared public infrastructure | `preview` or `preprod` |
| Production | `mainnet` |

mnkit projects target `local`, `preview`, and `preprod`. Mainnet is not an mnkit deploy target.

Source: [Networks and environments](https://docs.midnight.network/guides/networks-and-environments).
