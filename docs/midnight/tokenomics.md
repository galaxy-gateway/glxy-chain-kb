# Midnight tokenomics

As of 2026-12-31.

Midnight uses two components:

- **NIGHT** — transferable utility token. Used for staking, network security, and governance. Holding registered NIGHT entitles the holder to DUST.
- **DUST** — shielded, non-transferable resource used to pay transaction fees. DUST cannot be sent from one user to another.

NIGHT is not spent to use the network. Fees consume DUST. Registered NIGHT regenerates DUST over time.

Sources: [Dual-component tokenomics](https://docs.midnight.network/concepts/dual-component-tokenomics), [Midnight FAQ](https://midnight.network/faq), [DUST architecture](https://docs.midnight.network/concepts/dust-architecture).

## Generation rate and cap

Initial ledger parameters, which governance can change:

| Parameter | Initial value | Meaning |
| --- | --- | --- |
| Cap | 5 DUST per NIGHT | `night_dust_ratio = 5_000_000_000` Specks per Star |
| Generation rate | 8,267 Specks per Star per second | About 0.714 DUST per NIGHT per day |
| Time to cap | 604,815 seconds | About 7 days, the same for any NIGHT amount |
| Grace period | 3 hours | How far a DUST spend timestamp may sit from block time |

1 NIGHT = 10^6 Stars. 1 DUST = 10^15 Specks. Older material that says 1 DUST = 10^6 Specks is wrong; the ledger constants are authoritative.

While the backing NIGHT UTXO stays unspent, its DUST UTXO grows linearly to the cap and then stays there. When the backing NIGHT UTXO is spent, that DUST starts decaying at the same rate. Change from a partial spend creates a new NIGHT UTXO whose DUST generation starts from zero.

Sources: [DUST architecture](https://docs.midnight.network/concepts/dust-architecture), [midnight-ledger DUST spec](https://github.com/midnightntwrk/midnight-ledger/blob/main/spec/dust.md), [Managing DUST](https://docs.midnight.network/guides/manage-dust).

## Registration

Holding NIGHT does not generate DUST until the NIGHT is registered to a DUST address.

On Midnight test networks, a wallet registers its own tNIGHT. Lace labels the button Generate tDUST.

On Mainnet, most NIGHT is still held on Cardano as cNIGHT. The holder registers a Cardano reward address together with a Midnight DUST public key. Midnight observes cNIGHT UTXOs at that Cardano address and creates matching DUST UTXOs. As of 2026-12-31, the public registration dApp is the cNgD DApp linked from the [environment reference](https://docs.midnight.network/relnotes/network). Registration must finalize on Cardano and reach a Midnight node, which the docs say takes about 12 hours.

Registration spends the NIGHT UTXOs it covers and recreates them. The new UTXOs keep the same total NIGHT, but their identifiers and creation times change, and ongoing DUST generation starts from that respend. Do not re-register NIGHT that is already generating DUST unless the registration is missing or must be redirected. A needless respend restarts generation from zero on the new UTXOs.

Spending registered NIGHT, including a transfer to yourself, starts decay on the old DUST UTXO. The NIGHT that arrives gets a new DUST UTXO that starts from zero.

Sources: [Managing DUST](https://docs.midnight.network/guides/manage-dust), [DUST architecture](https://docs.midnight.network/concepts/dust-architecture), [Funding a wallet](https://docs.midnight.network/guides/acquire-tokens).

## Ledger 9 DUST reset

The ledger 9 upgrade reset DUST once.

- Mainnet: cNIGHT-backed registrations were replayed automatically to the full cap. Holders did not register again.
- Preview: the chain relaunched. Faucet tNIGHT had to be requested and registered again. cNIGHT-backed registrations carried over.
- Preprod: registrations that were not backed by cNIGHT were cleared and had to be registered again.

Source: [Ledger 9 upgrade](https://docs.midnight.network/relnotes/ledger-9).

## Sponsorship

Because DUST cannot be transferred, a user with no DUST cannot receive a DUST payment. Another wallet can sponsor the fee: the user still proves, balances, and signs, and the sponsor adds a DUST fee offer. The sponsor pays only the fee and cannot change the call.

Source: [DUST architecture](https://docs.midnight.network/concepts/dust-architecture).
