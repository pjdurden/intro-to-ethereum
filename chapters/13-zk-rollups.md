# 13 · ZK / Validity Rollups

> The other way to convince L1 a batch was honest ([Chapter 11](11-rollup-blueprint.md#what-inherits-l1-security-actually-means)). Instead of *assuming* validity and waiting to catch fraud ([Chapter 12](12-optimistic-rollups.md)), a validity rollup **proves correctness up front** with a cryptographic proof L1 can check cheaply.

---

## The core idea

For every batch, the rollup generates a **validity proof**: a small cryptographic object asserting *"I executed this batch against the old state root and correctly arrived at this new state root."* L1 runs a **verifier** that accepts or rejects the proof in **one cheap step** — without re-executing the batch.

<p align="center">
  <img src="../assets/zk-prove-verify.svg" alt="ZK rollup: prover emits a succinct proof, L1 verifier checks it cheaply" width="680">
</p>

The magic property: **verifying is far cheaper than executing.** The prover does enormous work to produce the proof; the verifier does tiny work to check it. That asymmetry is what lets L1 trust a huge batch by inspecting a few kilobytes.

> "ZK" is a slight misnomer here. These proofs are prized for being **succinct** (small + fast to verify), not for hiding anything — a rollup's data is public. The zero-knowledge property is mostly incidental to scaling.

---

## SNARK vs STARK

The two proof systems in use, at a glance:

| | **SNARK** | **STARK** |
|---|---|---|
| Proof size | very small | larger |
| Verify cost | cheapest | higher (still cheap vs re-execution) |
| **Trusted setup** | **needed by many** (a one-time ceremony; if compromised, fake proofs possible), but not all: [Halo](https://eprint.iacr.org/2019/1021) works without one | **none** — trustless setup |
| Quantum resistance | no (relies on elliptic curves) | **yes** (hash-based) |

Both rest on the same cryptographic lineage as [Chapter 03](03-cryptography.md): hard math problems that make forging a valid proof infeasible.

---

## Why finality is fast

There's **no challenge window**. The proof *is* the guarantee — once L1's verifier accepts it, the new state root is final. Nobody needs days to maybe-disprove it, because validity was established before acceptance.

- **Withdrawals finalize quickly** (as soon as a proof is verified on L1) — no ~7-day wait.
- The cost moves up front: **proving is computationally heavy** (specialized hardware, latency to generate proofs).

```mermaid
flowchart LR
    B[Batch executes] --> P[Prover generates<br/>validity proof]
    P --> V[L1 verifier checks proof]
    V -->|accept| F[State root final<br/>immediately]
    V -->|reject| R[Batch rejected]
```

---

## The trust model

| Assumption | Needed? |
|---|---|
| At least one honest watcher (as in optimistic) | **No** — validity is unconditional, not policed |
| Trust the prover's honesty | **No** — a false statement can't produce a valid proof |
| Data available on L1 | **Yes** — still needed to *use* the chain and reconstruct state ([Chapter 14](14-data-availability.md)) |
| Trusted setup intact | Yes, for SNARKs that use one; STARKs avoid it |

This is stronger than optimistic's 1-of-N honesty: correctness is **mathematically enforced**, not socially enforced. The remaining liability is the proof system itself (bugs in the circuit, or a botched setup).

---

## Trade-offs vs Optimistic ([Chapter 12](12-optimistic-rollups.md))

| | **Optimistic** | **ZK / Validity** |
|---|---|---|
| Correctness | catch fraud after (1-of-N honest) | proven up front (cryptographic) |
| Withdrawal latency | ~7 days | fast (post-proof) |
| Up-front cost | low | high (proving) |
| EVM compatibility | easy | historically hard; "zkEVMs" closing the gap |

> The industry trajectory is toward ZK: as proving gets cheaper and zkEVMs mature, "prove it up front" beats "wait a week to maybe-catch-a-lie." Optimistic rollups led on EVM compatibility first; validity rollups are catching up.

---

## Key takeaways

- A **validity proof** asserts correct execution; L1's **verifier** checks it cheaply — verifying ≪ executing.
- **SNARK** (tiny, often needs a trusted setup) vs **STARK** (bigger, no setup, post-quantum).
- **No challenge window → fast finality**; cost shifts to heavy proving. Trust is **cryptographic**, not 1-of-N honest — but data must still be on L1.

➡️ Next: [**14 · Data Availability**](14-data-availability.md) — the other half of "inherits L1 security," and where blobs come in.
