# Midnight overview

As of 2026-12-31.

Midnight is a partner chain: a specialized layer-1 that runs alongside Cardano. It is not a Cardano layer-2. Transactions on Midnight are independent of Cardano, and Midnight does not roll up to Cardano. Midnight uses Cardano for shared security and for observing NIGHT that is held on Cardano as a native asset.

Sources: [Midnight FAQ](https://midnight.network/faq), [Networks and environments](https://docs.midnight.network/guides/networks-and-environments).

## What it is for

Midnight is built for data protection. A contract can keep private inputs off the public ledger and still prove that a state transition followed the contract rules. The public chain stores the proof and the disclosed public transcript. It does not store the private inputs.

Source: [Smart contracts on Midnight](https://docs.midnight.network/concepts/how-midnight-works).

## Shielded and unshielded state

Midnight has two kinds of token state.

| Kind | What is public | Typical use |
| --- | --- | --- |
| Unshielded | Balances and transfers are visible, like a public token | NIGHT held on Midnight; public contract payments |
| Shielded | Values, types, and holders are hidden; a zero-knowledge proof shows the spend is valid | Private coins via Zswap |

NIGHT is the unshielded utility token. DUST is a shielded, non-transferable fee resource. See [tokenomics.md](tokenomics.md).

A Midnight contract cannot hold, receive, send, or read cNIGHT, which is NIGHT held on Cardano as a Cardano native asset. Registered cNIGHT can still generate DUST that pays fees on Midnight. Moving NIGHT itself from Cardano to Midnight needs the protocol bridge, which as of 2026-12-29 was not enabled on Mainnet.

Sources: [Midnight FAQ](https://docs.midnight.network/troubleshoot/faq), [Networks and environments](https://docs.midnight.network/guides/networks-and-environments).

## How a contract call works

A Compact contract compiles to circuits. Off-chain code gathers private inputs. The circuit produces a public transcript and a zero-knowledge proof. The chain checks the proof against the circuit's verifier key, then applies the public transcript to ledger state.

`disclose()` is required when a circuit writes a value to public ledger state or branches on a value that must become public. Without it, the compiler rejects the contract.

Sources: [Smart contracts on Midnight](https://docs.midnight.network/concepts/how-midnight-works), [Create your first Midnight contract](https://docs.midnight.network/getting-started/hello-world).

## Where to go next

- Token model: [tokenomics.md](tokenomics.md)
- Networks: [networks.md](networks.md)
- First contract: [howto-hello-world.md](howto-hello-world.md)
