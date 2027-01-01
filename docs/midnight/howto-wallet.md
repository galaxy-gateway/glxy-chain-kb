# How to set up a Midnight wallet

As of 2026-12-31.

This page describes the public setup path. It does not record any wallet that already exists. Never paste a recovery phrase, password, or address into this repository, a chat log, or a commit.

## Lace

Lace is Input Output's multi-chain wallet. For Midnight it is a browser extension, not the Lace mobile app. Lace needs a local proof server.

1. Install the Lace extension from [lace.io](https://www.lace.io/).
2. Create a new wallet, or restore one from a recovery phrase that you keep offline.
3. Set a wallet password and store the recovery phrase offline. The phrase is the only recovery path.
4. Select the Midnight network you intend to use: Preview, Preprod, or Mainnet.
5. Point the proof server at a local instance, usually `http://localhost:6300`.
6. Start the local proof server before you ask Lace to prove a transaction.

Lace 2.1.0 and later expose `getProvingProvider()`. Current Lace builds identify themselves with the reverse-DNS id `io.lace.wallet`. On Brave, disable Shields so a dApp can reach the local proof server.

Sources: [Community wallets](https://docs.midnight.network/sdks/community/wallets/community-wallets-overview), [Integrate a wallet](https://docs.midnight.network/sdks/community/wallets/community-wallets-integration), [Leaderboard tutorial](https://docs.midnight.network/tutorials/leaderboard/overview).

## 1AM

1AM is a Midnight-first wallet. It is community-maintained. Midnight docs list Chrome and Firefox extensions and iOS and Android apps.

1. Install 1AM from [1am.xyz](https://1am.xyz/) or the store listing linked there.
2. Create or recover a wallet.
3. Choose the network: Preview, Preprod, Mainnet, or local.
4. Store the recovery phrase offline and set a password.
5. Wait for the wallet to sync.

1AM can prove in the browser. It injects at `window.midnight['1am']` with reverse-DNS id `com.midnight.1am`. Confirm the current proving mode in the wallet settings; beta builds have changed whether WASM proving is enabled.

Sources: [Community wallets](https://docs.midnight.network/sdks/community/wallets/community-wallets-overview), [1AM install notes](https://1am.xyz/install-beta).

## After the wallet exists

1. On Preview or Preprod, fund the wallet with tNIGHT. See [howto-faucet.md](howto-faucet.md).
2. Register that NIGHT for DUST. See [howto-register-dust.md](howto-register-dust.md).
3. On Mainnet there is no faucet. Use real NIGHT, and register cNIGHT if the NIGHT is held on Cardano.

Source: [Funding a wallet](https://docs.midnight.network/guides/acquire-tokens).
