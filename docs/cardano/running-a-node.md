# Running a Cardano node

As of 2026-12-31.

A Cardano node stores the chain and serves local clients over a node socket. Midnight nodes also need a Cardano node plus cardano-db-sync, because Midnight observes Cardano.

## Disk and memory

Measured and published figures differ. Use the stricter published requirement for the job, and leave headroom.

| Source | Network | Disk | RAM |
| --- | --- | --- | --- |
| cardano-node 11.1.3 release notes | Mainnet | 300 GB free, 350 GB recommended | 24 GB with the in-memory ledger; 8 GB with the on-disk backend, marked pending confirmation |
| Cardano Developer Portal install page | Mainnet | 300 GB minimum, 500 GB+ recommended | 24 GB |
| Intersect mainnet sync report for node 11.2.4, run 2026-12-14 to 2026-12-16 | Mainnet | Chain size 241.49 GB | Peak RSS 18.77 GiB on the test host |
| Midnight Cardano-node guide, checked 2026-12-30 | Mainnet Cardano side | 320 GB NVMe | 32 GB or more; 60,000 IOPS or better; 4 cores |
| Midnight Cardano-node guide | Preview or Preprod | 40 GB NVMe minimum | 16 GB or more; 30,000 IOPS |
| cardano-db-sync README, requirements dated May 2025 | Mainnet node + db-sync + Postgres | 700 GB or more | 64 GB or more |

The brief for this knowledge base said the Mainnet chain was about 250 GB and growing about 1 GB per month. The 11.2.4 sync report measured 241.49 GB in mid-December 2026. Treat "about 250 GB" as a rounded planning figure, not a measured size. Growth is real; the official minimum is 300 GB free.

Practical planning sizes used by operators of this knowledge base, not official minima:

- 1 TB NVMe for a Mainnet node alone
- 2 TB NVMe if the same machine also runs db-sync and PostgreSQL

Sources: [11.1.3 release notes](https://github.com/IntersectMBO/cardano-node/releases/tag/11.1.3), [Installing cardano-node](https://developers.cardano.org/docs/operators/node/installing-cardano-node/), [Mainnet sync report 11.2.4](https://tests.cardano.intersectmbo.org/test_results/sync_reports/mainnet_11_2_4.html), [Midnight: set up Cardano node](https://docs.midnight.network/nodes/cardano-node), [cardano-db-sync README](https://github.com/IntersectMBO/cardano-db-sync).

## Which node version

| Network | Version |
| --- | --- |
| Mainnet | 11.2.4 |
| Preprod | 11.2.4 |
| Preview | 12.0.1, with Dijkstra configuration |

Upgrading from 11.1.x to 11.2.4 requires a ledger replay. The configuration files shipped with 11.2 are in the envelope format and cannot be read by nodes older than 11.2.

Sources: [11.2.4 release notes](https://github.com/IntersectMBO/cardano-node/releases/tag/11.2.4), [12.0.1 release notes](https://github.com/IntersectMBO/cardano-node/releases/tag/12.0.1).

## Fast sync with Mithril

Syncing Mainnet from genesis takes more than a day. Mithril publishes stake-certified snapshots. A node can restore from a snapshot and then catch up the remaining blocks.

Follow the official Mithril guide for the client install, aggregator endpoint, and verification keys of the target network:

- [Bootstrap a Cardano node](https://mithril.network/doc/manual/getting-started/bootstrap-cardano-node/)
- [Running a Cardano node](https://developers.cardano.org/docs/operators/node/running-cardano/)

Download with ancillary files when the guide says the node needs them for fast bootstrap. Point the node at the restored database path.

## db-sync pairing

| Network | db-sync | Node |
| --- | --- | --- |
| Mainnet | 13.9.0.1 | 11.2.4 |
| Preprod | 13.9.0.1 | 11.2.4 |
| Preview | preview-12 pre-release | 12.0.1 |

db-sync 13.9.0.1 cannot follow a network on protocol version 12. Preview needs the preview-12 build. That build reports version 13.9.0.1 and is not for Mainnet.

Source: [DB Sync 13.9.0.1](https://github.com/IntersectMBO/cardano-db-sync/releases/tag/13.9.0.1), [DB Sync preview-12](https://github.com/IntersectMBO/cardano-db-sync/releases/tag/preview-12).

## Midnight dependency

A Midnight node needs a persistent connection to PostgreSQL populated by cardano-db-sync. Midnight's published Cardano-side hardware table is higher than the bare Cardano node minimum: 32 GB RAM, 320 GB NVMe, 60,000 IOPS on Mainnet.

Source: [Set up Cardano node](https://docs.midnight.network/nodes/cardano-node).
