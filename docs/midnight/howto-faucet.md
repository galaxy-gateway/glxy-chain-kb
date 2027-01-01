# How to get tNIGHT from a faucet

As of 2026-12-31.

Test networks use tNIGHT and tDUST. These tokens have no real value. Mainnet has no faucet.

| Network | Faucet | Amount per request |
| --- | --- | --- |
| Preview | [midnight-tmnight-preview.nethermind.dev](https://midnight-tmnight-preview.nethermind.dev/) or `faucet.preview.midnight.network` | 5,000 tNIGHT |
| Preprod | [midnight-tmnight-preprod.nethermind.dev](https://midnight-tmnight-preprod.nethermind.dev/) or `faucet.preprod.midnight.network` | 5,000 tNIGHT |
| Mainnet | None | — |

Each faucet rate-limits requests per address per day.

## Steps

1. Open the wallet on the same network as the faucet.
2. Copy the unshielded address. The faucet rejects shielded addresses and DUST addresses. Official docs describe the unshielded address prefix; do not paste the address into this repository.
3. Open the faucet for that network.
4. Paste the address, complete the captcha, and request tokens.
5. Wait until the tNIGHT balance appears. Docs say this usually takes a couple of minutes.
6. Register the tNIGHT for DUST. Holding tNIGHT alone does not pay fees. See [howto-register-dust.md](howto-register-dust.md).

On the local `undeployed` network there is no faucet. The genesis wallet is pre-funded, and the local funding menu can send tNIGHT to other local wallets.

Source: [Funding a wallet](https://docs.midnight.network/guides/acquire-tokens), [Networks and environments](https://docs.midnight.network/guides/networks-and-environments).
