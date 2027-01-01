# Fees and slippage on Cardano DEXs

As of 2026-12-31.

This is a cost-structure note. It is not advice. Fee numbers change. Read the live quote before signing.

## Cost pieces

A Cardano DEX swap usually has more than one cost.

| Piece | What it is | Who sets it |
| --- | --- | --- |
| Network fee | Cardano fee for the order transaction, and again if a cancel is needed | Protocol, from transaction size |
| Pool fee | Percent of the trade, paid to liquidity providers, usually inside the quoted price | The pool |
| Batcher or scooper fee | Flat ADA paid to the operator that executes the order | The DEX |
| Aggregator fee | Extra fee if an aggregator routes the order | The aggregator |
| Order deposit | ADA locked with the order and returned on fill or refund | The DEX |
| Slippage | Difference between the quoted output and the output at execution | Pool depth, trade size, and competing orders |

A plain ADA transfer is on the order of 0.17 ADA. A swap transaction is larger, so its network fee is higher. CIP-9 describes the fee formula: a fixed term plus a per-byte term.

Source: [Cardano fees overview on the developer portal](https://developers.cardano.org/), [Minswap introduction](https://docs.minswap.org/).

## Why small orders cost more

Flat fees do not shrink with trade size. A batcher fee and a network fee that are small next to a large order are a large percent of a small order. Compare the all-in cost, not only the pool fee.

Published fee tables disagree on whether Minswap still charges a user batcher fee. One 2026 guide says Minswap removed the user-facing batcher fee in May 2025. Another aggregator fee table still lists 2 ADA. Treat both as unverified until the live Minswap quote shows the fee. SundaeSwap, WingRiders, and Splash fees are pool- or version-specific and must be read from the quote.

Sources: [Minswap swap guide, checked 4 September 2026](https://catsky.io/cardano/how-to-swap-tokens-on-minswap/), [Surge fee breakdown](https://docs.surgecardano.com/fees-tiers-and-staking/fee-breakdown).

## Slippage

Constant-product pools move the price as the trade size grows relative to pool depth. The order should carry a minimum received amount. If the fill would be worse than that minimum, the order should fail or park rather than fill at any price.

On some venues an unfilled order parks until the user cancels it. Cancelling costs another network fee. Minswap has been reported to refund an order that cannot fill; other venues may not. Confirm the current behavior in the venue docs.

## What to record

If a daily note mentions a fee, record the venue, the date, and the source. Do not record operator order sizes, wallet balances, or transaction hashes.
