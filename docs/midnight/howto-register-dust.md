# How to register NIGHT for DUST

As of 2026-12-31.

Fees on Midnight are paid in DUST. DUST appears only after NIGHT is registered for DUST generation.

## Test networks, Lace

1. Fund the wallet with tNIGHT. See [howto-faucet.md](howto-faucet.md).
2. In Lace, open the Midnight wallet and choose Generate tDUST.
3. Review and confirm the registration transaction.
4. Wait for the tDUST balance to start rising. Generation is linear and reaches the cap in about a week.

Source: [Funding a wallet](https://docs.midnight.network/guides/acquire-tokens).

## Test networks, wallet SDK

The same registration can be done from code with `registerNightUtxosForDustGeneration`. The wallet SDK path needs Node.js 22 or later, a local proof server, and, on Preprod, a Blockfrost Midnight Preprod project token in the environment. Do not commit that token.

Source: [Funding a wallet](https://docs.midnight.network/guides/acquire-tokens), [Managing DUST](https://docs.midnight.network/guides/manage-dust).

## Mainnet, cNIGHT

On Mainnet, register the Cardano reward address together with a Midnight DUST public key. The cNgD dApp linked from the [environment reference](https://docs.midnight.network/relnotes/network) does this. Gero 2.8.0 and later can do it from the wallet. After the Cardano registration finalizes and Midnight observes it, about 12 hours according to the docs, the cNIGHT generates DUST on Midnight.

cNIGHT registration generates DUST. It does not put NIGHT into a Midnight wallet. A contract that must receive NIGHT on Midnight needs NIGHT on Midnight, which currently requires the bridge. The bridge was not enabled on Mainnet as of 2026-12-29.

Sources: [Networks and environments](https://docs.midnight.network/guides/networks-and-environments), [Midnight FAQ](https://docs.midnight.network/troubleshoot/faq).

## Do not re-register without a reason

Registration spends the covered NIGHT UTXOs and recreates them. Generation on the new UTXOs starts from that respend. If the wallet is already generating DUST, leave the registration alone.

After the ledger 9 upgrade:

- Mainnet cNIGHT registrations were replayed. Do not register them again for that reason.
- Preprod registrations that were not backed by cNIGHT were cleared and had to be registered again.
- Preview faucet tNIGHT had to be requested and registered again after the relaunch.

Sources: [Managing DUST](https://docs.midnight.network/guides/manage-dust), [Ledger 9 upgrade](https://docs.midnight.network/relnotes/ledger-9), [DUST architecture](https://docs.midnight.network/concepts/dust-architecture).
