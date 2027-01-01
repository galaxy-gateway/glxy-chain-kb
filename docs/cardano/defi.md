# Cardano DeFi

As of 2027-01-01.

This page lists non-custodial venues only. A non-custodial DEX asks the user's own wallet to sign. The user keeps the keys. This page is not a recommendation to trade.

## Non-custodial DEXs

| Venue | Site | Notes |
| --- | --- | --- |
| Minswap | [minswap.org](https://minswap.org/) | AMM. Orders are batched. See [Minswap docs](https://docs.minswap.org/) |
| SundaeSwap | [sundae.fi](https://www.sundae.fi/) | AMM. V3 scoop fees are set by governance parameters |
| WingRiders | [wingriders.com](https://www.wingriders.com/) | AMM, including stableswap pools |
| Splash | [splash.trade](https://www.splash.trade/) | Pools and an order-book style venue |
| Genius Yield | [geniusyield.co](https://www.geniusyield.co/) | Order-book DEX |
| DEX aggregators | Examples: DexHunter, and other aggregators that route across Cardano pools | An aggregator still settles through the user's wallet |

Confirm the current app URL and contracts from the project's own docs before connecting a wallet. Do not paste pool identifiers or wallet addresses into this repository.

## Venue status notes

- **Minswap, as of 2027-01-01:** trading was paused on 2026-12-30 after an attack on the farming wallet and restored early on 2026-12-31 (CET). Minswap says pools, LP deposits, and staked MIN were not touched and it was not a smart-contract exploit; only farming and staking rewards were hit. Yield Farming and MIN Staking are paused, and a plan for the snapshotted rewards will follow. Root cause not yet published. Sources: [@MinswapDEX](https://x.com/MinswapDEX/status/2138441468507255197), [Daily on Cardano](https://www.dailyoncardano.com/read/ada-01302-minswap-recovery-epoch-677-dec-31).

## How a typical Cardano AMM swap works

1. The wallet builds an order and locks the input tokens plus any required deposit.
2. The user signs in their own wallet.
3. A batcher or scooper executes the order against a pool in a later transaction.
4. The user receives the output tokens, or cancels a parked order if the venue allows it.

Until the batcher fills the order, the tokens are committed to that order. Slippage limits belong in the order. See [../trading/fees-and-slippage.md](../trading/fees-and-slippage.md).

## What this page excludes

Custodial exchanges, lending positions, and any instruction to buy or sell. Market-structure notes live under `docs/trading/`.
