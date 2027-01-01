# Cardano overview

As of 2026-12-31.

Cardano is a proof-of-stake blockchain. Its native asset is ADA. Development is grouped into phases, and ledger rules change by named eras at hard forks.

Sources: [Development phases and eras](https://docs.cardano.org/about-cardano/evolution/eras-and-phases), [Cardano architecture](https://developers.cardano.org/docs/developers/curriculum/fundamentals/cardano-components.md).

## Phases and eras

Phases: Byron, Shelley, Goguen, Basho, Voltaire.

| Era | What it added |
| --- | --- |
| Byron | Federated launch |
| Shelley | Decentralized block production and staking |
| Allegra | Token locking |
| Mary | Native tokens |
| Alonzo | Plutus smart contracts |
| Babbage | Reference inputs, inline datums, reference scripts |
| Conway | On-chain governance, DReps, Constitutional Committee |
| Dijkstra | Protocol version 12. Live on Preview as of 2026-12-28. Not live on Mainnet as of 2026-12-31 |

Since Conway, an era change is a governance action. Stake pool operators, DReps, and the Constitutional Committee vote according to the rules for that action type.

Sources: [Eras and phases](https://docs.cardano.org/about-cardano/evolution/eras-and-phases), [cardano-node 12.0.1 release](https://github.com/IntersectMBO/cardano-node/releases/tag/12.0.1).

## eUTxO

Cardano uses the extended UTXO model. A transaction consumes unspent outputs and creates new ones. An output can carry ADA, native tokens, a datum, and a script. Scripts decide whether an output may be spent. This is different from an account-balance model: there is no global account nonce, and a dApp must pick the exact outputs it spends.

Native tokens are first-class ledger assets. They do not need a custom token contract.

Source: [Cardano architecture](https://developers.cardano.org/docs/developers/curriculum/fundamentals/cardano-components.md).

## Ouroboros

Ouroboros is the consensus family. Stake pools produce blocks. The chance to produce a block follows delegated stake. Mainnet and Preprod use the current Praos-family rules of their era. Preview, after Dijkstra, also runs Linear Leios: a block can announce an endorser block, a committee votes with BLS keys, and a later block can certify that endorser block.

Sources: [cardano-node 12.0.0 release notes](https://github.com/IntersectMBO/cardano-node/releases/tag/12.0.0), [Intersect post on the first Preview Leios certificate](https://www.dailyoncardano.com/read/leios-preview-84-certificates-usdcx-nist-dec-31).

## Staking and delegation

An ADA holder can delegate stake to a stake pool without giving up custody. The pool produces blocks. Rewards are paid to the stake address. Delegation can be changed. Spending ADA does not require undelegating first, but the stake snapshot rules decide which epoch a change affects.

Source: [Eras and phases](https://docs.cardano.org/about-cardano/evolution/eras-and-phases).

## DReps and governance

In Conway, an ADA holder delegates voting power to a DRep, or registers as a DRep. DReps vote on governance actions. The Constitutional Committee votes on constitutionality. Stake pool operators vote on some action types, including hard-fork initiation, and do not vote on a new constitution.

A governance action is submitted, voted, ratified, and then enacted. Ratification is not the same event as a hard fork.

Sources: [Cardano research overview](https://cardano.org/research/), [governance.md](governance.md).
