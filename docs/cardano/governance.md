# Cardano governance

As of 2027-01-01.

Conway governance is on chain. An action is submitted with a deposit, voted during a window, ratified if the required bodies meet their thresholds, and then enacted.

## Who votes

| Body | Role |
| --- | --- |
| DReps | Vote with delegated ADA voting power |
| Constitutional Committee | Votes whether an action is constitutional |
| Stake pool operators | Vote on some action types, including hard-fork initiation |

Stake pool operators do not vote on a new constitution. A constitution action needs DRep approval and Constitutional Committee approval.

Source: [Cardano research overview](https://cardano.org/research/), [Cardanoscan action record](https://cardanoscan.io/govAction/gov_action1ugpmu8760gh6rzvugdf4kk6ae34ylgtge4esrxac9a0rrxhfze2sq9a46cv).

## Constitution and guardrails vote

A New Constitution action, "Update the Constitution and Guardrails Script for Dijkstra Era Parameters", was submitted on 2026-12-22. Voting closes on 2027-01-24 at 21:44 UTC.

The action updates the constitution and guardrails for Dijkstra-era parameters. It does not set those parameter values, and it does not itself start the Dijkstra hard fork. A later hard-fork action is a separate step.

Thresholds reported for this action: 75% DRep approval and 5 of 7 Constitutional Committee votes. As of late December 2026, published tallies were well below both thresholds, with a large share of DRep stake not yet voted. Tallies change until the window closes. Read a live explorer before treating any percentage as current.

Sources: [Cardanoscan](https://cardanoscan.io/govAction/gov_action1ugpmu8760gh6rzvugdf4kk6ae34ylgtge4esrxac9a0rrxhfze2sq9a46cv), [Decentralised News, 23 December 2026](https://decentralised.news/cardano-dijkstra-constitution-guardrails-vote), [DRepTalk](https://dreptalk.com/c/governance-actions/).

## 2027 treasury Net Change Limit (draft)

As of 2027-01-01, Intersect's refined draft of the 2027 Net Change Limit is 315 million ADA, down from the 520 million first proposed, after DReps shared budget input. It is a draft, not an on-chain action. Feedback is open until 2027-01-09 12:00 UTC. Source: [@IntersectMBO, 31 December 2026](https://x.com/IntersectMBO/status/2138732009891807232).

## How an agent should follow an action

1. Identify the action by its governance action id on a public explorer.
2. Record the expiry time in UTC.
3. Record DRep and committee results separately.
4. Do not treat submission, ratification, and hard-fork enactment as the same event.
5. Do not paste reward addresses, voter addresses, or transaction hashes from operator activity into this repository. Public action ids on explorers are enough to find the vote.
