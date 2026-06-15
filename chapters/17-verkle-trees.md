# 17 · Verkle Trees & the Frontier

> The MPT ([Chapter 02](02-merkle-and-mpt.md)) is correct and battle-tested — and its **proofs are too big** for the next thing Ethereum wants: **stateless clients**. This closing chapter is the leading plan to fix that, and an honest note that the frontier is still moving.

---

## The problem: MPT witnesses are huge

To prove a single value in a Merkle Patricia Trie, you must supply the **sibling hashes at every node along the path** ([Chapter 02](02-merkle-and-mpt.md#merkle-proof)). Ethereum's branch nodes are **16-way**, so each level can require **up to 15 sibling hashes** — and a real state proof touches many levels and many keys.

The result: a **witness** (the bundle of proofs needed to verify a block against the state root) is **megabytes**. That's fine when every validator already stores the full state and doesn't need a witness. It is fatal for the goal below.

---

## The goal: statelessness

A **stateless client** verifies a block **without storing the entire state** — it's handed the block plus a **witness** containing exactly the state the block touches, and checks everything against the known state root.

This directly serves the trilemma ([Chapter 10](10-why-scale-off-chain.md#the-scaling-trilemma)): if you don't need hundreds of GB of state on disk to validate, **far more people can run a validating node**, strengthening decentralization. But statelessness only works if witnesses are **small**. With MPT-sized witnesses, it doesn't.

---

## The fix: vector commitments

Verkle trees keep the *shape* of the idea — a tree whose root commits to everything below — but **replace hashing with a vector commitment**.

- In an MPT, a branch node commits to its children by **hashing them together**; to prove one child you must **reveal all the siblings**.
- A **vector commitment** lets a node commit to **all its children in one short commitment**, and prove that "child *i* equals *X*" with a **constant-size proof that reveals nothing about the other children**.

No siblings to ship → the witness collapses.

<p align="center">
  <img src="../assets/verkle-vs-mpt.svg" alt="MPT proof ships many sibling hashes; Verkle ships one short commitment per level" width="700">
</p>

| | **MPT (today)** | **Verkle (planned)** |
|---|---|---|
| Branching | 16-way | **256-way** (wide + shallow) |
| Per-level proof | up to 15 sibling hashes | **one short commitment, no siblings** |
| Block witness | ~megabytes | **~hundreds of KB** |
| Commitment primitive | Keccak-256 hash | **vector commitment** |

> Same tree-of-commitments concept as Merkle ([Chapter 02](02-merkle-and-mpt.md)); the win is purely in *how a node commits to its children*. Swapping hashes for vector commitments turns "reveal all siblings" into "reveal nothing but one proof."

---

## What does the committing?

Ethereum's Verkle design uses **IPA-based Pedersen commitments** (an *inner-product argument* over the Banderwagon curve) — chosen specifically so there's **no trusted setup**. This is a different primitive from the **KZG commitments** used for blobs ([Chapter 14](14-data-availability.md#eip-4844-blobs-proto-danksharding)), though both belong to the same family of polynomial/vector commitments that make "prove one element succinctly" possible.

The wider, shallower **256-way** tree means fewer levels, and each level contributes only a small proof — so total witness size stays manageable even across many touched keys.

---

## Honest status: the frontier moves

In Ethereum's roadmap this upgrade is **"the Verge"** — making the chain verifiable with small witnesses. As of early 2026 it is **planned, not shipped**, and the design is genuinely contested:

- **Verkle trees** were the long-standing front-runner.
- But improvements in **STARK proving** ([Chapter 13](13-zk-rollups.md#snark-vs-stark)) revived a competing idea: keep a simple **binary Merkle tree** (often over a hash like Poseidon) and make witnesses small by **STARK-proving the state transition** instead of switching commitment schemes. This avoids new, less-battle-tested elliptic-curve cryptography and is **post-quantum**.

> Treat the destination as settled and the vehicle as open: Ethereum **will** move to small-witness, stateless-friendly state — whether via Verkle's vector commitments or a STARK-proved binary tree is the live debate. Either way, the MPT of [Chapter 02](02-merkle-and-mpt.md) is the *current* design, not the final one.

---

## Key takeaways

- MPT proofs require **all sibling hashes per level**, making witnesses **megabytes** — too big for **stateless clients**.
- **Verkle trees** swap hashing for **vector commitments**: a node commits to all children at once and proves one with a **constant-size, sibling-free** proof, shrinking witnesses to hundreds of KB and widening the tree to **256-way**.
- Ethereum's Verkle uses **IPA/Pedersen** commitments (no trusted setup). The goal — **small-witness statelessness ("the Verge")** — is committed; **Verkle vs a STARK-proved binary tree** is still being decided.

---

🎉 **End of Part III — and the book.** From a single trie ([01](01-tries.md)) to the EVM that executes on it ([16](16-evm.md)) to the state structure of the future ([17](17-verkle-trees.md)), you've now got the whole stack.

⬅️ Back to the [**README**](../README.md) · Revisit [**02 · Merkle & MPT**](02-merkle-and-mpt.md)
