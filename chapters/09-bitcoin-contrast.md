# 09 · Bitcoin Contrast: Why UTXO Blocks Contracts

> Everything in this book — the world-state MPT ([Chapter 04](04-accounts-and-state.md)), persistent contract storage, gas-metered computation ([Chapter 05](05-transactions.md)) — assumes a **global, persistent state**. Bitcoin doesn't have one. This chapter is why, and why that's the whole reason Ethereum exists.

---

## The UTXO model — no persistent state

Bitcoin tracks **Unspent Transaction Outputs (UTXOs)**, not account balances.

- Transactions **consume** existing outputs and **create** new ones.
- Your "balance" = the **sum of UTXOs** that reference your address.
- There is **no place for contract state to live between transactions**. State doesn't persist; it's destroyed and recreated with every spend.

```mermaid
flowchart LR
    subgraph Ethereum["Ethereum — account model"]
      acc["address → {balance, storage}"] --> persist["state persists & accumulates"]
    end
    subgraph Bitcoin["Bitcoin — UTXO model"]
      u1[UTXO] --> tx[tx consumes + creates] --> u2[new UTXO]
      tx -.-> none["no slot for persistent state"]
    end
```

---

## Bitcoin Script — limited by design

Bitcoin Script answers exactly one question, in isolation: **"does this unlocking script satisfy that locking script?"**

- **No loops.**
- **No persistent storage.**
- **No access to chain state.**

It is **Turing-incomplete by design**. The upside: no halting problem, so **no gas mechanism is needed**. The downside: **no arbitrary computation is possible.**

> Ethereum made the opposite trade: a Turing-complete EVM *needs* gas precisely because computation can loop forever, and gas is what bounds it ([Chapter 05](05-transactions.md#gas)). Bitcoin avoided the problem by refusing the capability.

---

## Workarounds people have tried

| Approach | What it does | Why it falls short |
|---|---|---|
| **Cardano eUTXO** | UTXOs carry a **datum** (arbitrary data) + a validator script; state travels *with* the UTXO, consumed and recreated each interaction. | Avoids a global state trie, but **composability is hard** — contracts calling contracts is awkward because state is **fragmented** across UTXOs. |
| **BitVM** | Encodes Turing-complete computation into Script via **challenge–response fraud proofs**; computation happens off-chain, Bitcoin only adjudicates disputes. | Doesn't change the UTXO model; **very limited in practice**. |
| **RSK** | EVM-compatible **sidechain**, pegged to Bitcoin via a federation. | A workaround *beside* Bitcoin, **not a change to Bitcoin itself**. |

**Bitcoin's own UTXO model still has no native support for stateful contracts.** Cardano shows the model can be extended for them, on a separate chain.

---

## The historical fork

In October **2013**, Vitalik Buterin sent the team behind **Mastercoin**, a protocol built on top of Bitcoin, a proposal to generalize its contracts with a scripting language. They were impressed but **not interested in dropping everything to go in that direction**. By December he had a design of his own ([his account](https://vitalik.eth.limo/general/2017/09/14/prehistory.html)): **Ethereum**, with the account model and global state that make everything in the previous eight chapters possible.

> The UTXO-vs-account split isn't a detail — it's the fork in the road. One chain optimized for being *hard money with a deliberately small attack surface*; the other for being a *world computer*. Both choices are coherent; they're just different answers to "what is a blockchain for?"

---

## Key takeaways

- **UTXO has no persistent state** — there's nowhere for contract variables to live between transactions.
- **Bitcoin Script is Turing-incomplete by design** — no loops, no storage, no chain access (so no gas needed, but no general computation).
- Workarounds (eUTXO, BitVM, RSK) bend around the model but don't change it. Ethereum grew out of a more general contract design that the Mastercoin team did not take up in 2013.

---

⬅️ Back to the [**README**](../README.md) · Start over at [**01 · Tries**](01-tries.md)
