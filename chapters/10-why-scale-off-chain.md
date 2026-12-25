# 10 · Why Scale Off-Chain

> *Part II begins here.* The L1 you've just read ([Chapters 01–09](01-tries.md)) is secure and decentralized — and deliberately slow. This chapter is why throughput is capped, and why Ethereum's answer is to move execution **off-chain** while keeping trust **on-chain**.

---

## The scaling trilemma

A blockchain wants three things at once, and can cheaply have only two:

| Property | Means |
|---|---|
| **Decentralization** | anyone can run a node on modest hardware |
| **Security** | expensive to attack (cf. [Chapter 06](06-consensus.md)) |
| **Scalability** | high transaction throughput |

```mermaid
flowchart TB
    D[Decentralization] --- S[Security]
    S --- Sc[Scalability]
    Sc --- D
    X(("pick the<br/>third for free?<br/>not on L1")) 
```

Ethereum L1 deliberately picks **decentralization + security**. The cap follows directly: **every full node re-executes every transaction** ([Chapter 07](07-block-lifecycle.md)). If you raise throughput by demanding beefier nodes, fewer people can run them, and you've traded away decentralization.

> You can't make every node do more work without making nodes rarer. So the L1 keeps per-node work low on purpose — and scales *elsewhere*.

---

## The naive fixes, and why they fail

| Idea | Why it's rejected |
|---|---|
| **Bigger blocks** | more data per block → heavier nodes → centralization. |
| **Faster slots** | less time to propagate/attest → more forks, weaker security. |
| **Many independent chains (siloed L1s)** | each new chain has its *own*, smaller validator set → each is **less secure**, and moving between them needs trusted bridges. |

The thing all three sacrifice is the thing L1 exists to protect. So the scaling has to happen **without adding work to L1 nodes or fragmenting security**.

---

## The rollup-centric roadmap

Ethereum's chosen path: **execution moves off-chain; L1 becomes a settlement and data-availability layer.**

- Thousands of transactions execute on a **Layer 2** (a *rollup*).
- The L2 posts a compressed summary — plus enough data — **back to L1**.
- L1 nodes don't re-run the L2's transactions. They store the data and, when needed, **adjudicate correctness** ([Chapters 12](12-optimistic-rollups.md)–[13](13-zk-rollups.md)).

Because the trust still bottoms out at L1, a rollup **inherits L1 security** without making L1 nodes do more execution.

```mermaid
flowchart LR
    subgraph L2["Layer 2 — execution"]
      T[1000s of txns] --> E[execute cheaply off-chain]
    end
    E --> P[post data + state root]
    P --> L1["Layer 1 — settlement + data availability"]
    L1 --> sec[("security inherited<br/>from L1")]
```

> This is the whole pivot: **do most of the scaling on top of the base layer.** The L1 stays small enough for anyone to verify; the rollups do the volume.

L1 is not frozen, though. Fusaka raised the recommended gas limit from 36M to **60M** ([EIP-7935](https://eips.ethereum.org/EIPS/eip-7935)), and a longer-term plan has validators check a **proof** of each block instead of re-executing it ([ethereum.org on scaling](https://ethereum.org/roadmap/scaling/)).

---

## Key takeaways

- The **trilemma** forces a choice; L1 picks decentralization + security, which caps throughput because every node re-executes everything.
- Bigger blocks / faster slots / siloed chains all pay with the property L1 is protecting.
- The **rollup-centric roadmap** scales mostly *above* L1: execute off-chain, settle on-chain, inherit L1 security.

➡️ Next: [**11 · The Rollup Blueprint**](11-rollup-blueprint.md) — the architecture every rollup shares.
