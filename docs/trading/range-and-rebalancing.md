# Range and rebalancing concepts

As of 2026-12-31.

This page defines market-structure ideas. It is not advice, and it does not describe any position, size, or result in currency units.

## Range

A range is a band between a lower and an upper price, or between a lower and an upper ratio. Inside the band, price is treated as oscillating. Outside the band, the range assumption has failed. A range rule needs an exit or a re-estimate when price leaves the band. Without that, the rule keeps acting on a band that the market has left.

## Bollinger bands

A Bollinger band is a moving average with an upper and lower envelope, usually a chosen number of standard deviations of recent prices. The band widens when recent volatility rises and narrows when it falls. Touching a band is a description of where price sits relative to its recent distribution. It is not, by itself, a trade instruction.

## Grid trading

A grid places a ladder of buy and sell levels across a range. As price moves through a level, the grid records a fill at that level and the opposite order at a neighboring level. Grid results depend on the range holding, on fees at every fill, and on what happens when price leaves the range. A grid that ignores fees can look better on paper than it is after costs.

## Rebalancing bands

A rebalancing band holds a target mix, for example half of a two-asset portfolio in each asset by value. The rule trades only when the mix drifts outside a band around that target. Inside the band, it does nothing. The band width decides how often fees are paid.

A 50/50 rebalancing band is a portfolio rule. Pure mean reversion is a price rule that buys weakness and sells strength relative to a mean. They are different rules. Fees hit both, and they hit a high-turnover mean-reversion rule more often.

## Backtest lesson recorded by the operators

In the operators' own backtest, a simple 50/50 rebalancing band beat pure mean reversion after fees. This knowledge base records that lesson only. It does not publish the amounts, the venue fills, the window, or the resulting holdings. A later daily entry may add the method if it can be stated without those details. Until then, treat the sentence as an internal lesson, not as a published performance claim.

## Fees belong in the comparison

On Cardano DEXs, a round trip pays network fees, pool fees, and sometimes a batcher fee. A rule that trades often must clear those costs before it can beat a rule that trades rarely. See [fees-and-slippage.md](fees-and-slippage.md).
