# 12 · Optimistic Rollups

> The first of the two ways to satisfy L1 that an L2 batch was honest ([Chapter 11](11-rollup-blueprint.md#what-inherits-l1-security-actually-means)). The name says the mechanism: **assume the batch is valid, and let anyone prove otherwise.**

---

## The core bet

When a sequencer posts a state root, L1 does **not** verify the execution up front. It **optimistically accepts** the root as correct — and opens a window during which anyone can submit a **fraud proof** showing it isn't.

- **No challenge during the window → finalized.**
- **A valid fraud proof → the bad root is reverted and the proposer is slashed.**

<p align="center">
  <img src="../assets/optimistic-challenge.svg" alt="Optimistic rollup challenge window timeline" width="680">
</p>

> The system is cheap *in the common case*: honest batches need no proof at all — just a posted root and its data. You only pay for verification when someone actually cheats.

---

## Fraud proofs

A fraud proof is a way to make L1 adjudicate a **single disputed step** of execution without re-running the whole batch.

- The challenger and proposer **narrow the dispute** (interactive bisection) down to **one instruction** they disagree on.
- L1 then executes **just that one step** on-chain and sees who was right. Cheap for L1; decisive.
- This leans on L1 having the **data** ([Chapter 14](14-data-availability.md)) to reconstruct the contested state, and on Merkle proofs ([Chapter 02](02-merkle-and-mpt.md)) to pin down the exact pre/post state of that step.

```mermaid
flowchart LR
    A[Disputed batch] --> B[Bisect: halve the<br/>execution trace]
    B --> C{agree so far?}
    C -->|yes| B
    C -->|no, here| D[L1 runs the single<br/>contested instruction]
    D --> E[Honest party wins<br/>liar is slashed]
```

---

## Why withdrawals take ~7 days

The challenge window must be **long enough that an honest challenger can always get a fraud proof included on L1**, even if a censoring sequencer or congested L1 tries to delay them. That safety margin is why **withdrawing from an optimistic rollup to L1 takes ~7 days**: L1 won't release your funds until the window has closed with no successful challenge.

> The delay isn't waiting for confirmations — it's the **liveness budget for whistleblowers.** Shorten it and a brief censorship attack could push a fraudulent root past challenge. (Third-party "fast withdrawal" bridges paper over the wait by fronting you funds for a fee, but that's a separate trust assumption, not the rollup's.)

---

## The trust model

| Assumption | Needed? |
|---|---|
| **At least one honest party** watching and able to challenge | **Yes** — security rests on it |
| Data is available on L1 | **Yes** — no data, no fraud proof ([Chapter 14](14-data-availability.md)) |
| Trust the sequencer's *honesty* | **No** — only its *liveness*; lies get caught |

This is a **1-of-N honesty** assumption: as long as *one* honest verifier exists and can reach L1, fraud cannot stick.

---

## Trade-offs vs ZK ([Chapter 13](13-zk-rollups.md))

| | Optimistic |
|---|---|
| **Up-front cost** | low — no proof unless challenged |
| **Withdrawal latency** | high (~7 days) |
| **EVM compatibility** | easy — runs ordinary EVM execution |
| **Security style** | catch fraud *after the fact* (1-of-N honest) |

---

## Key takeaways

- **Assume valid, allow challenge:** roots are accepted optimistically; a **fraud proof** can revert a bad one and slash the proposer.
- Fraud proofs **bisect** to a single instruction L1 can cheaply re-run — which requires on-L1 data.
- The **~7-day** window is the time budget that guarantees an honest challenger can act; it's why withdrawals are slow. Security is **1-of-N honest**.

➡️ Next: [**13 · ZK / Validity Rollups**](13-zk-rollups.md) — prove correctness up front instead of disproving fraud later.
