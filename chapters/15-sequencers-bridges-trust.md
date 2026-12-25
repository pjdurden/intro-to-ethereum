# 15 · Sequencers, Bridges & Trust

> Rollups inherit L1 security for *correctness* ([12](12-optimistic-rollups.md), [13](13-zk-rollups.md)) and *data* ([14](14-data-availability.md)). But day-to-day they still lean on a centralized operator — the **sequencer** — and on **bridges** to move funds. This last chapter of Part II is about what's still trusted, and the escape hatches that keep it honest.

---

## The sequencer

The **sequencer** is the component that orders L2 transactions, executes them, and posts batches to L1 ([Chapter 11](11-rollup-blueprint.md)). Today, most rollups run a **single, centralized sequencer**. That buys real benefits — and concentrates real power.

| The sequencer **can't** | The sequencer **can** |
|---|---|
| Steal funds (validity is enforced — [12](12-optimistic-rollups.md)/[13](13-zk-rollups.md)) | **Censor** your transactions (refuse to include them) |
| Forge an invalid state root | **Reorder** transactions / extract **MEV** ([Chapter 08](08-validator-economics.md#apr-in-practice)) |
| Rewrite finalized history | **Go offline**, halting the L2 |

> The key distinction: a rollup sequencer's power is over **liveness and ordering, not theft.** It can ruin your day; it can't take your money — because correctness and data still bottom out on L1.

---

## Escape hatches: forced inclusion & self-exit

Because the sequencer *can* censor or vanish, rollups provide ways to bypass it — anchored on L1:

- **Forced inclusion (L1 → L2):** submit your transaction **directly to the rollup's L1 contract**. After a delay, the rollup is *obligated* to include it, or it's not a valid chain. This defangs censorship.
- **Self-exit / escape hatch:** because the data is on L1 ([Chapter 14](14-data-availability.md)), you can prove your L2 balance against the latest state root and **withdraw to L1 without the sequencer's cooperation**.

```mermaid
flowchart LR
    U[User] -->|normal path| Seq[Sequencer]
    Seq --> L1[(L1 contract)]
    U -->|censored? go around| L1
    L1 -->|forced inclusion / self-exit| Settle[Funds + state on L1]
```

> These hatches are *why* a centralized sequencer is tolerable. The trust is bounded: worst case, you route around it through L1. A design without forced inclusion would make sequencer censorship unanswerable — so it would not truly inherit L1 security.

---

## Decentralizing the sequencer

The active frontier. Approaches in the wild:

- **Shared / decentralized sequencer sets** — many parties run sequencing under consensus, removing the single point of failure.
- **Based (L1-sequenced) rollups** — let L1 proposers themselves sequence the rollup, inheriting L1's liveness and censorship-resistance directly.
- **PBS-style separation** — split *proposing* from *building* to limit any one party's MEV/censorship power.

No single winner yet; the goal is to keep the throughput of a fast operator while removing its ability to censor or stall.

---

## Bridges: where the real risk lives

Moving assets between L1 and an L2 (or between L2s) goes through a **bridge**, and bridges have been the single **largest source of catastrophic hacks** in the ecosystem.

| Bridge type | Trust |
|---|---|
| **Native rollup bridge** (the canonical L1 contract) | strong — secured by the rollup's own validity + DA + escape hatch |
| **Third-party / external bridge** (lock-and-mint, multisig, liquidity network) | weak — security = that bridge's own (often a **multisig** or external validator set) |

> The rollup's *native* bridge is as trustworthy as the rollup. Most bridge disasters were **third-party** bridges whose multisig or validator set got compromised — a trust assumption entirely separate from, and weaker than, L1. The "fast withdrawal" services that skip the optimistic ~7-day wait ([Chapter 12](12-optimistic-rollups.md#why-withdrawals-take-7-days)) are this same external-trust category.

---

## Putting Part II together

```mermaid
flowchart TB
    Why[10 · Why scale off-chain] --> BP[11 · Rollup blueprint]
    BP --> OP[12 · Optimistic: fraud proofs]
    BP --> ZK[13 · ZK: validity proofs]
    OP --> DA[14 · Data availability + blobs]
    ZK --> DA
    DA --> Trust[15 · Sequencers, bridges & trust]
```

A rollup is **trustless where it counts** (correctness + data, anchored on L1) and **trusted-but-bounded where it's convenient** (a sequencer for speed, with L1 escape hatches as the backstop). The decentralization roadmap is the work of shrinking that second category.

---

## Key takeaways

- The **sequencer** controls ordering and liveness — it can **censor, reorder/extract MEV, or halt**, but **can't steal or forge**, because validity + data live on L1.
- **Forced inclusion** and **self-exit** are the L1-anchored escape hatches that make a centralized sequencer tolerable; **decentralizing the sequencer** is the active frontier.
- **Native bridges** are as safe as the rollup; **third-party bridges** carry separate, weaker trust and are where most catastrophic hacks have happened.

---

🎉 **That's Part II.** You can now trace a transaction from a private key ([03](03-cryptography.md)) through L1 state and consensus ([04](04-accounts-and-state.md)–[09](09-bitcoin-contrast.md)), up to a rollup that scales it ([10](10-why-scale-off-chain.md)–[15](15-sequencers-bridges-trust.md)) — and explain every trust assumption along the way.

➡️ Next: [**16 · The EVM**](16-evm.md) — Part III opens the black boxes.

⬅️ Back to the [**README**](../README.md) · Revisit [**10 · Why Scale Off-Chain**](10-why-scale-off-chain.md)
