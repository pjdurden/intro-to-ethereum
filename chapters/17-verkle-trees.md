# 17 · Verkle Trees & the Frontier

> The MPT ([Chapter 02](02-merkle-and-mpt.md)) is correct and battle-tested — and its **proofs are too big** for the next thing Ethereum wants: **stateless clients**. This closing chapter explains **Verkle trees**, for years the leading plan to fix that, and why the plan has since moved to a **binary tree**.

---

## The problem: MPT witnesses are huge

To prove a single value in a Merkle Patricia Trie, you must supply the **sibling hashes at every node along the path** ([Chapter 02](02-merkle-and-mpt.md#merkle-proof)). Ethereum's branch nodes are **16-way**, so each level can require **up to 15 sibling hashes** — and a real state proof touches many levels and many keys.

The result: a **witness** (the bundle of proofs needed to verify a block against the state root) is **megabytes**: about 3.5 MB for 1,000 values ([ethereum.org](https://ethereum.org/roadmap/verkle-trees/)), and around 18 MB in the worst case estimated by [EIP-6800](https://eips.ethereum.org/EIPS/eip-6800). That's fine when every validator already stores the full state and doesn't need a witness. It is fatal for the goal below.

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

| | **MPT (today)** | **Verkle (proposed, now set aside)** |
|---|---|---|
| Branching | 16-way | **256-way** (wide + shallow) |
| Per-level proof | up to 15 sibling hashes | **one short commitment, no siblings** |
| Average proof for one account | ~3 kB | **~200 bytes** ([EIP-6800](https://eips.ethereum.org/EIPS/eip-6800)) |
| Witness for 1,000 values | ~3.5 MB | **~150 kB** ([ethereum.org](https://ethereum.org/roadmap/verkle-trees/)) |
| Commitment primitive | Keccak-256 hash | **vector commitment** |

> Same tree-of-commitments concept as Merkle ([Chapter 02](02-merkle-and-mpt.md)); the win is purely in *how a node commits to its children*. Swapping hashes for vector commitments turns "reveal all siblings" into "reveal nothing but one proof."

---

## What does the committing?

Ethereum's Verkle design uses **IPA-based Pedersen commitments** (an *inner-product argument* over the Banderwagon curve) — chosen specifically so there's **no trusted setup**. This is a different primitive from the **KZG commitments** used for blobs ([Chapter 14](14-data-availability.md#eip-4844-blobs-proto-danksharding)), though both belong to the same family of polynomial/vector commitments that make "prove one element succinctly" possible.

The wider, shallower **256-way** tree means fewer levels, and each level contributes only a small proof — so total witness size stays manageable even across many touched keys. It is not tiny in every case: Vitalik Buterin put the worst case at about **2.6 MB** per block at a 30M gas limit ([2024 estimate](https://vitalik.eth.limo/general/2024/10/23/futures4.html)).

---

## Honest status: the frontier moved

In Ethereum's roadmap this goal is **"the Verge"** — making the chain verifiable with small witnesses. As of December 2026 nothing has shipped, and **Verkle trees are no longer the plan** ([ethereum.org](https://ethereum.org/roadmap/verkle-trees/)):

- The Verkle proposal, [EIP-6800](https://eips.ethereum.org/EIPS/eip-6800), is marked **Stagnant**.
- The current proposal is a **partitioned binary tree**, [EIP-8297](https://eips.ethereum.org/EIPS/eip-8297), which builds on the earlier [EIP-7864](https://eips.ethereum.org/EIPS/eip-7864). Both are **drafts**, and no network upgrade is scheduled to include the switch.

Why the change?

- **Quantum computers:** Verkle commitments rest on elliptic curves, which a quantum computer could break. A binary tree needs only a hash function.
- **Better provers:** as STARK-style proofs ([Chapter 13](13-zk-rollups.md#snark-vs-stark)) get faster, a whole block's state access can be proved at once, so tiny native proofs matter less.
- **Binary beats 16-way anyway:** with one sibling per level instead of fifteen, a proof in a tree of 2²⁴ items shrinks from 2,880 bytes to **768** ([EIP-7864](https://eips.ethereum.org/EIPS/eip-7864)).

The hash function is still open: the drafts use BLAKE3 as a placeholder.

> Treat the destination as steady and the vehicle as unfinished: small-witness, stateless-friendly state is the goal, and a binary tree is today's candidate. Until an upgrade ships it, the MPT of [Chapter 02](02-merkle-and-mpt.md) is what Ethereum runs on.

---

## Key takeaways

- MPT proofs require **all sibling hashes per level**, making witnesses **megabytes** — too big for **stateless clients**.
- **Verkle trees** swap hashing for **vector commitments**: a node commits to all children at once and proves one with a **constant-size, sibling-free** proof, shrinking a 1,000-value witness from about 3.5 MB to 150 kB and widening the tree to **256-way**.
- Ethereum's Verkle design uses **IPA/Pedersen** commitments (no trusted setup), which a quantum computer could break. The goal, **small-witness statelessness ("the Verge")**, stands, but the proposal has moved to a **hash-based binary tree** (EIP-8297, a draft with no upgrade scheduled).

---

🎉 **End of Part III — and the book.** From a single trie ([01](01-tries.md)) to the EVM that executes on it ([16](16-evm.md)) to the state structure of the future ([17](17-verkle-trees.md)), you've now got the whole stack.

⬅️ Back to the [**README**](../README.md) · Revisit [**02 · Merkle & MPT**](02-merkle-and-mpt.md)
