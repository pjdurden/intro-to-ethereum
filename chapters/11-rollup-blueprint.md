# 11 · The Rollup Blueprint

> Every rollup — optimistic or ZK — shares the same skeleton. Learn it once here; [Chapters 12](12-optimistic-rollups.md) and [13](13-zk-rollups.md) only differ in *how they convince L1 the off-chain execution was honest*.

---

## The three jobs of a blockchain, split across layers

A monolithic L1 does **execution**, **settlement**, and **data availability** all in one place. A rollup keeps execution off-chain and leans on L1 for the other two.

| Job | Where it happens in a rollup |
|---|---|
| **Execution** — run the transactions | **L2** (off-chain, cheap, fast) |
| **Settlement** — agree the canonical state / resolve disputes | **L1** (via a posted state root + a verification mechanism) |
| **Data availability** — make the inputs public so anyone can check | **L1** ([Chapter 14](14-data-availability.md)) |

<p align="center">
  <img src="../assets/rollup-dataflow.svg" alt="Rollup data flow: execute on L2, post data and state root to L1" width="680">
</p>

---

## The lifecycle of a rollup batch

1. **Users transact on L2.** Same accounts/EVM mental model as L1 ([Chapter 04](04-accounts-and-state.md)), but on the rollup.
2. **A sequencer orders and executes them.** It produces a new L2 state and a fresh L2 **state root** (the root of a Merkle tree over all L2 accounts, the same idea as on L1 — [Chapter 02](02-merkle-and-mpt.md); the exact tree varies by rollup).
3. **It batches + compresses** many transactions into one payload.
4. **It posts to L1:**
   - the **new state root** (for *settlement* — what L2 now claims is true), and
   - the **transaction data** (for *data availability* — so anyone can recompute and check it, [Chapter 14](14-data-availability.md)). Some ZK rollups post the resulting **state differences** instead, which is still enough to rebuild the state ([ethereum.org](https://ethereum.org/developers/docs/scaling/zk-rollups/)).
5. **L1 makes it canonical** once the rollup's correctness mechanism is satisfied ([optimistic](12-optimistic-rollups.md) or [ZK](13-zk-rollups.md)).

```mermaid
sequenceDiagram
    participant U as Users (L2)
    participant Seq as Sequencer
    participant L1 as Ethereum L1
    U->>Seq: submit txns
    Seq->>Seq: order + execute → new L2 state root
    Seq->>Seq: batch + compress
    Seq->>L1: post state root (settlement)
    Seq->>L1: post tx data (data availability)
    Note over L1: canonical once correctness is proven/unchallenged
```

---

## What "inherits L1 security" actually means

A rollup is only as trustless as **two guarantees**, both anchored on L1:

1. **Validity** — the posted state root really is the result of correctly executing the batch. (The mechanism differs: fraud proofs vs validity proofs.)
2. **Data availability** — the batch data is *actually published on L1*, so anyone can reconstruct L2 state and, if needed, exit **without the sequencer's cooperation** ([Chapter 15](15-sequencers-bridges-trust.md)).

> Miss either one and the label breaks. If data is withheld, you can't prove fraud even in an optimistic system; if validity isn't enforced, the sequencer can post a lie. **A "rollup" that keeps its data off-chain is not a rollup** — it's a validium, with weaker, off-L1 trust ([Chapter 14](14-data-availability.md#when-data-leaves-l1-validiums)).

---

## Rollup vs other "L2s"

| Type | Execution | Data | Trust |
|---|---|---|---|
| **Rollup** | off-chain | **on L1** | inherits L1 |
| **Validium** | off-chain | off-chain (committee/DAC) | trusts the data layer |
| **State channels / Plasma** | off-chain | mostly off-chain | weaker exit guarantees; largely superseded by rollups |

This book's Part II focuses on **rollups**, the design the roadmap ([Chapter 10](10-why-scale-off-chain.md)) centers on.

---

## Key takeaways

- A rollup splits the three jobs: **execution → L2**, **settlement + data availability → L1**.
- A batch's life: transact → sequence/execute → batch+compress → post **state root + data** to L1 → become canonical.
- "Inherits L1 security" = **validity** + **data availability**, both anchored on L1. Drop the data and it's a validium, not a rollup.

➡️ Next: [**12 · Optimistic Rollups**](12-optimistic-rollups.md) — proving honesty by letting anyone disprove fraud.
