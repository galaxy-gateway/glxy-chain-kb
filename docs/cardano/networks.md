# Cardano networks

As of 2026-12-31.

| Network | Role | Protocol as of 2026-12-31 | Node to run |
| --- | --- | --- | --- |
| Mainnet | Production | Conway, protocol version 11 | cardano-node 11.2.4 |
| Preprod | Long-lived test network that tracks Mainnet parameters | Conway, protocol version 11 | cardano-node 11.2.4 |
| Preview | Fast-moving test network | Dijkstra, protocol version 12 | cardano-node 12.0.1 |

cardano-node 11.2.4 was cleared for Mainnet on 2026-12-16. Versions 11.3.0, 12.0.0, and 12.0.1 are pre-releases and are not recommended for Mainnet.

Sources: [cardano-node 11.2.4](https://github.com/IntersectMBO/cardano-node/releases/tag/11.2.4), [Intersect weekly note, 20 December 2026](https://cardano.org/news/2026-12-20-intersect-weekly-update/), [cardano-node 12.0.1](https://github.com/IntersectMBO/cardano-node/releases/tag/12.0.1).

## Preview Dijkstra hard fork

Preview hard-forked to protocol version 12, the Dijkstra era, at 2026-12-28 00:00 UTC. The fork applies to Preview only. Mainnet and Preprod did not enter Dijkstra.

Preview operators need cardano-node 12.0.1 and the matching configuration, including the Dijkstra genesis. 12.0.1 corrected `minPoolMargin` in the Dijkstra genesis from 1.5% to 0%.

After the fork, stake pool operators can register BLS keys used to vote on Linear Leios endorser blocks. Keys activate after epoch N+3.

Sources: [TokenPost, 28 December 2026](https://www.tokenpost.com/news/technology/82809), [cardano-node 12.0.1 release notes](https://github.com/IntersectMBO/cardano-node/releases/tag/12.0.1), [cardano-node tests for 12.0.1](https://tests.cardano.intersectmbo.org/test_results/node/tag_12_0_1.html).

## First Linear Leios certificate on Preview

At 2026-12-31 00:01:56 UTC, Preview block 5,014,803 carried the first Linear Leios certificate. The endorser block had been announced in block 5,014,802. Intersect reported that 11 pools voted, representing 84.2% of stake, and that 4 signatures representing 82.2% of stake formed the on-chain certificate.

This is a Preview test result. It does not activate Leios on Mainnet.

Sources: Intersect announcement as mirrored by [Daily on Cardano, 31 December 2026](https://www.dailyoncardano.com/read/leios-preview-84-certificates-usdcx-nist-dec-31) and [CoinMarketCal](https://coinmarketcal.com/event/linear-leios-on-preview-14729744-1).

## Explorers

Use a public explorer for the network you are on. Do not paste addresses from operator wallets into this repository.

| Network | Examples |
| --- | --- |
| Mainnet | [cardanoscan.io](https://cardanoscan.io/), [cexplorer.io](https://cexplorer.io/) |
| Preprod | [preprod.cardanoscan.io](https://preprod.cardanoscan.io/) |
| Preview | [preview.cardanoscan.io](https://preview.cardanoscan.io/), [kleioscan.com](https://kleioscan.com/) for Leios |
