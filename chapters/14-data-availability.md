# 14 · Data Availability

> Both rollup types ([12](12-optimistic-rollups.md), [13](13-zk-rollups.md)) need one more thing from L1 besides settlement: the batch data must be **published** so anyone can reconstruct L2 state and exit without permission. This chapter is that half of "inherits L1 security" — and why **EIP-4844 blobs** exist.

---

## Why data availability is non-negotiable

A correct state root isn't enough on its own. You also need the **inputs** to be public, because:

- **Optimistic rollups** can't generate a fraud proof for data they can't see ([Chapter 12](12-optimistic-rollups.md)).
- **ZK rollups** prove correctness, but users still need the data to **know their own balance** and to **force an exit** if the sequencer disappears ([Chapter 15](15-sequencers-bridges-trust.md)).

> Validity answers *"was the math right?"* Data availability answers *"can I independently see what happened and act on it?"* A rollup needs **both**. Withheld data turns a trustless system into one where you depend on the sequencer's goodwill.

---

## The old way: calldata

Originally, rollups posted batch data as **calldata** in ordinary L1 transactions. That works but is **expensive and permanent**:

- It's stored by **every full node, forever** — far longer than a rollup actually needs.
- It **competes with normal transactions** for the same block gas, so rollup data and your Uniswap swap bid against each other.

Data availability was the single biggest cost in a rollup transaction — and the main thing standing between rollups and very low fees.

---

## EIP-4844: blobs ("proto-danksharding")

The key realization: **rollups don't need their data forever — only long enough** for challenges and reconstruction. EIP-4844 added a new data type, the **blob**, built around that.

<p align="center">
  <img src="../assets/blob-vs-calldata.svg" alt="EIP-4844 blobs vs calldata: cheap, temporary, separate fee market" width="680">
</p>

| Property | Calldata | **Blob** |
|---|---|---|
| Persistence | forever | **pruned after ~18 days** |
| Fee market | shared with normal gas | **separate blob fee market** |
| Cost to rollups | high | **much lower** |
| What L1 keeps long-term | the full data | only a **KZG commitment** to it |

How it works:

- A blob is a large chunk of data attached to a block but **not accessible to the EVM** — contracts only see a small **KZG commitment** (a cryptographic fingerprint, kin to a Merkle root from [Chapter 02](02-merkle-and-mpt.md)).
- Consensus nodes guarantee the blob was **available** for ~18 days — long enough for any fraud proof or reconstruction — then **prune** it.
- Blobs have their **own gas market**, so a busy rollup no longer drives up fees for ordinary users (and vice versa).

> "Available for long enough, then forgotten" is exactly matched to what rollups need. Permanence was wasted money; blobs stop paying for it.

---

## Danksharding — where it's heading

**EIP-4844 is "proto-danksharding": the blob mechanism, with a small fixed number of blobs per block.** Full **danksharding** scales the number of blobs up dramatically, using **data availability sampling (DAS)**: nodes verify a blob was published by **randomly sampling a few pieces** rather than downloading all of it — so the network can guarantee availability of far more data than any single node stores.

```mermaid
flowchart LR
    R[Rollup batch] --> Blob[Post as blob]
    Blob --> C[L1 keeps KZG commitment]
    Blob --> A[Consensus guarantees<br/>availability ~18 days]
    A --> Prune[Then pruned]
    A -. danksharding .-> DAS[Nodes sample pieces<br/>to scale blob count]
```

---

## When data leaves L1: validiums

If a system posts its data **off-chain** (to a committee or "data availability committee," or another DA network) instead of to L1, it's not a rollup — it's a **validium**. It can be cheaper still, but security now depends on that external data layer staying honest and online. **The DA choice is exactly what separates a rollup from a validium** ([Chapter 11](11-rollup-blueprint.md#rollup-vs-other-l2s)).

---

## Key takeaways

- **Data availability** = the batch inputs are public, so anyone can reconstruct L2 and exit unaided. Required alongside validity.
- **Calldata** made this permanent and expensive; **EIP-4844 blobs** make it **temporary (~18 days), cheap, and metered on a separate fee market**, keeping only a KZG commitment long-term.
- **Danksharding** scales blobs via **data availability sampling**. Posting data off-L1 makes it a **validium**, not a rollup.

➡️ Next: [**15 · Sequencers, Bridges & Trust**](15-sequencers-bridges-trust.md) — the parts that are still centralized, and the escape hatches that keep them honest.
