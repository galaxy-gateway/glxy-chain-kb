# Cardano data providers

As of 2026-12-31.

A data provider answers chain queries and can submit transactions so a client does not have to run a node. Provider choice changed during 2026.

## Blockfrost shutdown

Blockfrost announced on 2026-12-01 that its Cardano API is shutting down. It entered maintenance mode that day: no new accounts and no new features.

| Date | What closes |
| --- | --- |
| 2026-12-15 | Cardano Preview |
| 2026-12-30 | Cardano Preprod and IPFS |
| 2027-01-31 | Cardano Mainnet |

API keys work on each network until that network closes. Accounts and data are deleted no later than 2027-03-31. Blockfrost recommends Demeter by TxPipe for the Cardano API. Demeter does not provide IPFS or webhooks. Blockfrost recommends Filebase for IPFS.

This notice is about the Cardano Blockfrost API. Midnight docs, as of 2026-12-31, still list Blockfrost hosts for Midnight Preprod and Midnight Mainnet RPC and indexer. Re-check both products separately. See [../midnight/providers.md](../midnight/providers.md).

Source: [Blockfrost is Shutting Down](https://blog.blockfrost.io/blockfrost-is-shutting-down/).

## Alternatives

| Provider | Status as of 2026-12-31 | Notes |
| --- | --- | --- |
| Demeter | Available | Blockfrost-compatible Cardano REST API from TxPipe. Change the base URL and the key. No IPFS, no webhooks |
| Koios | Available | Community-run Cardano API. Public tier exists. No SLA |
| Maestro | Developer API retired | Reported retired on 2026-09-18. Do not plan a new integration on the old developer API |
| Self-hosting | Available | cardano-node plus db-sync, Ogmios, Kupo, or Dolos |

Demeter's Blockfrost-compatible base URL pattern is documented at [demeter.run/docs/blockfrost](https://demeter.run/docs/blockfrost). Koios public API: [api.koios.rest](https://api.koios.rest/api/v1).

Sources: [Blockfrost shutdown notice](https://blog.blockfrost.io/blockfrost-is-shutting-down/), [Demeter Blockfrost docs](https://demeter.run/docs/blockfrost), [Nexus provider comparison, updated 4 December 2026](https://nexus.gerowallet.io/blog/cardano-api-providers-compared/).

The brief listed Maestro as an alternative. Public reporting says Maestro's developer API retired on 2026-09-18. This page follows that later status.

## What to do

1. If a Cardano app still calls Blockfrost Preview or Preprod, move it. Those networks have already closed.
2. If a Cardano app calls Blockfrost Mainnet, move it before 2027-01-31.
3. Store provider keys in the local environment. Do not commit them.
4. For production reads that must not depend on a vendor, run a node and an indexer.
