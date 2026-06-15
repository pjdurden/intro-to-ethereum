# 04 · Accounts & the State Model

> An address ([Chapter 03](03-cryptography.md)) points at an **account**. All accounts together form the **world state**, stored as an MPT ([Chapter 02](02-merkle-and-mpt.md)). This chapter is where the data structures and the crypto meet.

---

## Two kinds of account

### EOA — Externally Owned Account

A regular wallet, **controlled by a private key**.

| Field | Meaning |
|---|---|
| `nonce` | transaction count — prevents **replay attacks** (each tx must use `nonce = current nonce`) |
| `balance` | ETH held, in **wei** |

### Contract account

**Controlled by code, not a key.**

| Field | Meaning |
|---|---|
| `nonce` | number of contracts **this account has deployed** |
| `balance` | ETH it holds |
| `codeHash` | `keccak256(bytecode)`; the bytecode itself is stored separately in the DB |
| `storageRoot` | root hash of **this contract's own storage MPT** |

> Same `nonce` field, two different meanings: for an EOA it counts *transactions sent*; for a contract it counts *contracts deployed*. Both exist to keep a monotonically increasing, replay-proof counter.

---

## The world state MPT

The world state maps:

```
address → { nonce, balance, codeHash, storageRoot }
```

```mermaid
flowchart LR
    SR["stateRoot"] --> WS["World State MPT"]
    WS --> A["EOA: nonce, balance"]
    WS --> C["Contract: nonce, balance, codeHash, storageRoot"]
    C -. hash pointer .-> ST["Storage MPT (this contract)"]
    ST --> s0["slot 0 → value"]
    ST --> s1["slot 1 → value"]
```

---

## Storage MPT — one tree per contract

Every contract has its **own separate MPT** hanging off its `storageRoot`. It stores the contract's variables as key→value **slots** (`slot 0`, `slot 1`, …).

- Physically, it lives in the **same LevelDB** as the world-state MPT.
- Logically, it's a **separate tree**. The world-state account record holds only a **hash pointer** (`storageRoot`) to it — not the tree itself.

This nesting is the elegant part: the world state doesn't grow with contract data. It just points at hashes, and each contract's storage is its own self-contained, independently-provable subtree.

---

## Three tries per block

Every block header commits to **three independent MPT roots**:

| Trie | Maps |
|---|---|
| **State trie** | `address → account` |
| **Transaction trie** | index → transaction in this block |
| **Receipts trie** | index → execution receipt (logs, gas used, status) |

All three are MPTs, all three roots sit in the **block header**, all three live in the **same LevelDB**. (Plus every contract's storage trie, which hangs off the state trie.)

> Committing all three roots into the header is what lets a light client verify *"this transaction ran and produced this log, against this state"* with just the header and a handful of Merkle proofs — never downloading the chain.

---

## Key takeaways

- **EOAs** are key-controlled; **contracts** are code-controlled and carry `codeHash` + `storageRoot`.
- The **world-state MPT** maps address → account; each contract's variables live in a **separate storage MPT** referenced by hash.
- Each block commits **three trie roots** (state, transactions, receipts) into its header — the basis for light-client verification.

➡️ Next: [**05 · Transactions**](05-transactions.md) — how state actually changes.
