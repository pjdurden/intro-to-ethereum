# 01 · Tries: Trie → Radix → Patricia

> Ethereum's entire state lives in a tree. Before you can understand the *Merkle Patricia Trie*, you need the "Patricia Trie" half. This chapter builds it up from the plain trie.

---

## Trie (prefix tree)

Each node represents **one character**. A key is a path from the root, one node per character.

```
        (root)
          |
          c
          |
          a
         / \
        r   t      -> "car", "cat"
```

- **Lookup / insert:** `O(k)` where `k` = key length. You walk one node per character.
- **Problem:** wasteful. The word `"internationalization"` is 20 nodes, most of them single-child chains carrying no branching information. Bad memory use, bad cache locality.

---

## Radix trie (compressed trie)

Collapse every chain of single-child nodes into **one node holding a string chunk**. `"roman"` is one node, not five.

- **On insert**, if a new key partially overlaps an existing chunk, **split at the divergence point**: the shared prefix becomes a parent, and the two diverging tails become children.
- Same `O(k)` lookup/insert as a trie, but **far fewer nodes** and **better cache locality**.

<p align="center">
  <img src="../assets/patricia-split.svg" alt="Radix trie insert splitting a chunk at the divergence point" width="640">
</p>

```mermaid
flowchart TB
    subgraph Before
      r1((root)) --> a1["romane"]
    end
    subgraph After
      r2((root)) --> p["roman"]
      p -->|e| c1["e → val"]
      p -->|u| c2["us → val"]
    end
```

---

## Patricia trie

A **PATRICIA** trie (*Practical Algorithm To Retrieve Information Coded In Alphanumeric*) is a radix trie with two extra rules:

1. **No node may have a single child** — collapse them away. Every internal node is a *real fork*.
2. **Edges store bit positions, not substrings** — "check bit N: go left (0) or right (1)".

### How lookup works

Walk down to a leaf using only bit checks, then do **one full key comparison** at the leaf to confirm.

Why a single comparison at the end is enough: if the candidate leaf doesn't match, **no other key in the tree could match either**. The bits you *didn't* test were never decision points — meaning no stored key diverges on them — so the leaf you landed on is the only possible match.

### Space

`O(n)` where **n = number of keys**, *not* key length. Because every internal node is a genuine fork, you can't have more internal nodes than you have leaves (minus one). Classic use: **IP routing tables** — an IPv4 address is a 32-bit integer that maps perfectly onto bit-indexed traversal.

---

## Why bits instead of characters?

| Property | Benefit |
|---|---|
| **Universal** | Works for strings, IPs, integers, hashes — anything is just bits. |
| **Exactly 2 children** | Binary branching → simpler, predictable node shape. |
| **CPU-native** | Bit tests and shifts are hardware primitives; trivial in silicon. |

---

## Key takeaways

- **Trie** = one char per node. Simple, wasteful.
- **Radix** = compress single-child chains; split on insert. Fewer nodes, same complexity.
- **Patricia** = radix + no single-child nodes + bit-indexed edges. Space is `O(#keys)`, leaf-comparison confirms a match, and it generalizes to any bit-string.

➡️ Next: [**02 · Merkle Trees & the MPT**](02-merkle-and-mpt.md) — add cryptographic hashing on top of this structure and you get Ethereum's state tree.
