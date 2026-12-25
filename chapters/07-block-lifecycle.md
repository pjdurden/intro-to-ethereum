# 07 · The Block Lifecycle

> One block, end to end — from proposer selection ([Chapter 06](06-consensus.md)) to finalized and rewarded. This chapter stitches the previous chapters into a single timeline.

---

## The timeline

```mermaid
sequenceDiagram
    participant R as RANDAO
    participant P as Proposer
    participant N as P2P Network
    participant C as Committees (128+ each)
    participant B as BLS aggregation
    participant F as Casper FFG

    R->>P: select proposer for this slot
    P->>P: assemble block (txns + stateRoot via MPT)
    P->>N: broadcast via gossip
    N->>C: deliver to committee
    C->>C: independently verify + sign attestations
    C->>B: signatures aggregated with BLS
    B->>F: attestations accumulate
    F->>F: ⅔ supermajority over 2 epochs → FINALIZED
    F->>P: rewards distributed
```

---

## Step by step

1. **RANDAO selects the proposer** for the slot ([Chapter 06](06-consensus.md#validator-selection--randao)).
2. **Proposer assembles the block** — pulls transactions from the mempool ([Chapter 05](05-transactions.md)), executes them, and commits the resulting **`stateRoot`** (plus the transactions, receipts and withdrawals roots) via the **MPT** ([Chapter 02](02-merkle-and-mpt.md)) into the header.
3. **Broadcast** via **P2P gossip** to the network.
4. **The slot's committees** — up to 64 of them, each with **at least 128 validators**, together 1/32 of the active set — independently **re-execute / verify** the block and sign **attestations** — votes on the block's validity and the chain head.
5. **BLS signatures are aggregated** ([Chapter 03](03-cryptography.md#bls--signatures-that-aggregate)) — identical votes from all of a slot's committees fold into one signature plus a bitfield of signers (since Pectra, [EIP-7549](https://eips.ethereum.org/EIPS/eip-7549)). A block carries up to 8 such aggregates.
6. **⅔ supermajority over 2 epochs → finalized** via **Casper FFG** — the block is now irreversible.
7. **Rewards distributed** ([Chapter 08](08-validator-economics.md)).

---

## What a committee attestation actually votes on

An attestation isn't a single yes/no — it's a bundle of votes, each rewarded separately ([Chapter 08](08-validator-economics.md#where-the-base-reward-goes)):

| Vote | What it asserts |
|---|---|
| **Source** | the last justified checkpoint I'm building from |
| **Target** | the checkpoint I think this epoch should justify |
| **Head** | the block I believe is the current chain tip (LMD-GHOST) |

**Timeliness matters:** an attestation included in the **very next slot** can earn all three rewards. The **head** reward is lost after that, the **source** reward after 5 slots; a correct **target** vote still pays for as long as the attestation can be included.

---

## Two clocks

It helps to hold two timescales at once:

- **Slot (12s):** one proposal + one round of attestations. The chain *tip* moves every slot via LMD-GHOST — fast, probabilistic.
- **Epoch (32 slots, ~6.4 min):** the unit of *finality*. Two consecutive epochs of ⅔ agreement make a checkpoint irreversible.

> A freshly proposed block is *likely* permanent within seconds, but only *economically final* after ~12–15 minutes. Exchanges waiting "N confirmations" are really waiting for that finality gap to close.

---

## Key takeaways

- A block flows: **propose → gossip → attest → aggregate → finalize → reward**.
- The proposer commits the state, transactions, receipts and withdrawals roots; the committees verify and vote (source/target/head); BLS folds matching votes into one signature.
- The **tip** advances every slot; **finality** arrives ~2 epochs later. Both clocks run at once.

> **Formulas and constants last checked 25 December 2026**, with Fusaka live on mainnet. Sources: [phase 0](https://github.com/ethereum/consensus-specs/blob/master/specs/phase0/beacon-chain.md), [Altair](https://github.com/ethereum/consensus-specs/blob/master/specs/altair/beacon-chain.md), [Deneb](https://github.com/ethereum/consensus-specs/blob/master/specs/deneb/beacon-chain.md) and [Electra](https://github.com/ethereum/consensus-specs/blob/master/specs/electra/beacon-chain.md) consensus specs.

➡️ Next: [**08 · Validator Economics**](08-validator-economics.md) — the numbers behind step 7.
