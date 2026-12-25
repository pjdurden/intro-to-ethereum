# 02 · Merkle Trees & the Merkle Patricia Trie

> A Patricia trie ([Chapter 01](01-tries.md)) gives you efficient key→value lookup. Hash every node and you also get **verifiability**: a single root hash that fingerprints the entire dataset, and proofs that an item exists without revealing the rest.

---

## Merkle tree

A binary tree where **every node stores `hash(left_child, right_child)`**. The **root hash** is a fingerprint of the entire dataset — change any leaf and the root changes.

Built over a flat list, so **position is the only address**. A Merkle tree can prove *"item X exists at position N"* but has **no key→value semantics** on its own.

```mermaid
flowchart TB
    R["ROOT = H(H12, H34)"]
    R --> H12["H12 = H(H1,H2)"]
    R --> H34["H34 = H(H3,H4)"]
    H12 --> H1["H1 = H(L1)"]
    H12 --> H2["H2 = H(L2)"]
    H34 --> H3["H3 = H(L3)"]
    H34 --> H4["H4 = H(L4)"]
```

---

## Merkle proof

To prove a key exists **without sending the full tree**: send the path from root to leaf plus the **sibling hashes** at each level. The verifier recomputes hashes bottom-up; if the result matches the known root, the proof is valid.

<p align="center">
  <img src="../assets/merkle-proof.svg" alt="Merkle proof recomputing hashes upward to the root" width="660">
</p>

- **`O(log n)` hashes** to prove anything.
- Sibling hashes act as **stand-ins for the rest of the tree** — you never see the rest, but you can't fake the siblings without breaking the hash function (collision resistance).

> **Mental model:** the proof is a receipt. You hand over just enough hashes that, when folded together upward, they *have to* produce the one root everyone already agrees on.

---

## Merkle Patricia Trie (MPT)

**Patricia trie + Merkle hashing at every node.** This adds **key→value semantics** on top of Merkle verifiability — the structure Ethereum actually uses.

### Three node types

| Node | Purpose |
|---|---|
| **Extension node** | A compressed **shared prefix** (the radix-trie chunk). |
| **Branch node** | An actual **fork** — up to **16 children** in Ethereum (one per hex *nibble*, 0–f) plus a value slot. |
| **Leaf node** | A **terminal** node holding the final key-end + value. |

> Keys are read as **hex nibbles** (4 bits at a time), which is why branch nodes are 16-way rather than binary. State and storage keys are **hashed** first; the per-block tries use the item's index as the key ([ethereum.org](https://ethereum.org/developers/docs/data-structures-and-encoding/patricia-merkle-trie/)).

### How it's stored

- In the classic layout, each node is stored in a key-value database (such as LevelDB) **keyed by its own hash**. Nodes shorter than 32 bytes are placed inside their parent instead.
- Nodes store their **children's hashes** (not their own).
- "Pointers" are **hashes, not memory addresses**. Two consequences fall out for free:
  - **Historical state**, if a node keeps it, is just an old root hash — keep the old root, you can still walk the old tree.
  - **Structural sharing** — unchanged subtrees are automatically reused across versions, because identical content hashes to the same key.

> Clients are free to store the trie differently, since only the root is part of the protocol. New Geth databases use a **path-based** layout by default: nodes are keyed by their position and only one version of the state is kept on disk, with diffs for recent changes ([Geth source](https://github.com/ethereum/go-ethereum/blob/master/core/rawdb/accessors_trie.go)).

```mermaid
flowchart TB
    root["stateRoot (hash)"] --> ext["Extension: shared prefix"]
    ext --> branch{"Branch (0..f)"}
    branch -->|3| leafA["Leaf: …key → account A"]
    branch -->|a| leafB["Leaf: …key → account B"]
    branch -->|f| ext2["Extension → deeper branch"]
```

---

## Where Ethereum uses the MPT

- **World state** — `address → account`
- **Transaction trie** — the block's transactions
- **Receipts trie** — per-transaction execution receipts
- **Withdrawals trie** — validator withdrawals in the block, since Shanghai ([EIP-4895](https://eips.ethereum.org/EIPS/eip-4895))
- **Storage trie** — one per contract, for its own variables ([Chapter 04](04-accounts-and-state.md))

---

## Key takeaways

- **Merkle tree** = hashes all the way up to one root; proves membership in `O(log n)` via sibling hashes.
- **MPT** = Patricia trie + Merkle hashing → verifiable key→value store.
- Nodes are content-addressed by hash, so unchanged subtrees can be shared, and old roots stay walkable where a client keeps the old nodes.

➡️ Next: [**03 · Cryptography**](03-cryptography.md) — the hash and signature primitives that make all of this trustless.
