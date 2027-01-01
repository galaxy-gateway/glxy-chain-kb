# Tracking the NIGHT/ADA ratio

As of 2026-12-31.

This is a market-structure note. It is not advice, and it does not describe any position or holding.

## CoinGecko has no ADA quote for NIGHT

The CoinGecko page for Midnight quotes NIGHT in USD and BTC. The listed spot markets are USD, USDT, and USDC pairs. There is no NIGHT/ADA quote on that page.

Source: [CoinGecko Midnight](https://www.coingecko.com/en/coins/midnight-3), checked 2026-12-31. ADA itself is quoted separately: [CoinGecko Cardano](https://www.coingecko.com/en/coins/cardano).

## Compute the ratio

Take both USD prices at the same timestamp:

```text
NIGHT_ADA = NIGHT_usd / ADA_usd
```

That ratio is ADA per NIGHT. Invert it if the question is NIGHT per ADA.

## Compare changes over the same window

A percent change in the ratio is not the difference of the two USD percent changes. If NIGHT's USD return over the window is `a` and ADA's USD return is `b`:

```text
ratio_return = (1 + a) / (1 + b) - 1
```

Use the same rolling window for both assets, and the same price source and timestamp convention. Mixing a CoinGecko NIGHT USD close with an ADA price from another venue adds noise that is not the ratio.

## Direct ADA markets

NIGHT also trades against ADA on Cardano venues and on some converters. A direct pool quote is a different measurement from the USD-ratio construction: it includes that pool's fee, depth, and timestamp. If both are used, label which one a figure came from.

Do not record operator trade sizes, fills, or balances in this repository.
