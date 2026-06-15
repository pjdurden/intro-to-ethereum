# 08 · Validator Economics

> Step 7 of the block lifecycle ([Chapter 07](07-block-lifecycle.md)) is "rewards distributed." This chapter is the math behind it: where validator yield comes from, why it shrinks as more ETH stakes, and how MEV changes the picture.

---

## The base reward formula

```
base_reward = (effective_balance / BASE_REWARD_FACTOR) / sqrt(total_active_stake)
```

- `BASE_REWARD_FACTOR = 64` (protocol constant).
- Reward scales with **`1 / sqrt(total_active_stake)`**, so as more ETH is staked, **everyone's reward shrinks** — but **sub-linearly**.

> **Doubling total stake cuts each validator's reward by ~30%, not 50%.** The square root is deliberate: it keeps total issuance from exploding as the validator set grows, while still rewarding early/scarce participation more.

---

## The four attestation components

A full attestation reward is split across the votes a validator casts ([Chapter 07](07-block-lifecycle.md#what-a-committee-attestation-actually-votes-on)):

| Component | Share of reward | Notes |
|---|---|---|
| **Target vote** | ~40% | the largest — finality-relevant |
| **Source vote** | ~22% | the checkpoint being built from |
| **Head vote** | ~22% | the current chain tip |
| **Proposer share** | ~16% (avg) | highly variable — you only earn it when *selected* to propose |

**Timeliness** modulates all of it: an attestation included in the next slot earns full value; later inclusion earns less.

---

## Proposer reward

When you're selected to propose (rare — roughly once per `total_validators` slots):

- **~1/8 of the committee's base rewards**, plus
- **all priority tips** from the transactions you include.

Recall EIP-1559 ([Chapter 05](05-transactions.md#eip-1559-fee-model)): the **base fee is burned**, so it never reaches the proposer — only the **tips** do.

---

## APR in practice

| Era | Staked ETH | APR |
|---|---|---|
| Early (few validators) | small | **8–10%** |
| Today | ~32M ETH | **~3–4%** |
| Sophisticated operators (with MEV-Boost) | — | **5–8%+** real yield |

**MEV-Boost** lets proposers auction their block space to builders who construct maximally-profitable blocks (arbitrage, liquidations), pushing real yield well above the protocol base rate for operators who run it.

---

## Participation cliff

Below **⅔ participation**, the **inactivity leak** ([Chapter 06](06-consensus.md#participation-cliff--the-inactivity-leak)) flips the sign: validators are **penalized instead of rewarded** until enough exit to restore a ⅔ majority. Rewards assume a healthy, mostly-online validator set.

---

## Slashing — the downside

**Double-signing** or **equivocation** → lose a portion of the **32 ETH** stake + get **ejected**. The loss scales with how many validators are slashed *at the same time* ([Chapter 06](06-consensus.md#slashing)) — a coordinated attack can cost the entire stake.

---

## Key takeaways

- Yield = `effective_balance / 64 / sqrt(total_stake)` — shrinks **~30% per doubling** of total stake, not 50%.
- Attestation rewards split **target 40% / source 22% / head 22% / proposer 16%**, all gated on **timeliness**.
- Proposers also collect **tips** (base fee is burned). Real APR is **~3–4%** base, **5–8%+** with MEV. Below ⅔ participation, rewards become **penalties**.

➡️ Next: [**09 · Bitcoin Contrast**](09-bitcoin-contrast.md) — why none of this is possible on Bitcoin's model.
