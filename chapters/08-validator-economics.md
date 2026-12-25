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

### `effective_balance` — 32 to 2048 ETH

`effective_balance` is the part of your stake that counts. Since Pectra (May 2025, [EIP-7251](https://eips.ethereum.org/EIPS/eip-7251)) its ceiling depends on the validator's withdrawal credentials:

| Credentials | Counts up to | Rewards above that |
|---|---|---|
| `0x01` | **32 ETH** | swept out to your address; they earn nothing while waiting |
| `0x02` (compounding) | **2048 ETH** | stay staked and **earn rewards themselves**, in 1 ETH steps |

**32 ETH is still the minimum** to activate. The base reward is proportional to `effective_balance`, so one 2048 ETH validator has the same base reward as sixty-four 32 ETH ones: consolidating saves machines and signatures, it does not raise the base reward rate.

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

When you're selected to propose (rare — and the chance is proportional to your `effective_balance`, so a 2048 ETH validator is picked 64 times as often as a 32 ETH one):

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

**Double-signing** or **equivocation** → lose a portion of your stake + get **ejected**. The immediate penalty is **1/4096 of `effective_balance`** ([Electra spec](https://github.com/ethereum/consensus-specs/blob/master/specs/electra/beacon-chain.md)): about 0.008 ETH on 32 ETH, 0.5 ETH on 2048 ETH. A second penalty scales with how many validators are slashed *at the same time* ([Chapter 06](06-consensus.md#slashing)) — a coordinated attack can cost the entire stake.

---

## Key takeaways

- Yield = `effective_balance / 64 / sqrt(total_stake)` — shrinks **~30% per doubling** of total stake, not 50%.
- A validator needs **32 ETH** to start and, with compounding credentials, can stake up to **2048 ETH** (EIP-7251). Rewards, proposal odds and slashing all scale with that balance.
- Attestation rewards split **target 40% / source 22% / head 22% / proposer 16%**, all gated on **timeliness**.
- Proposers also collect **tips** (base fee is burned). Real APR is **~3–4%** base, **5–8%+** with MEV. Below ⅔ participation, rewards become **penalties**.

> **Upgrade facts last checked 25 December 2026**, with Pectra (7 May 2025) and Fusaka (3 December 2025) live on mainnet. Sources: [EIP-7251](https://eips.ethereum.org/EIPS/eip-7251), [Electra consensus spec](https://github.com/ethereum/consensus-specs/blob/master/specs/electra/beacon-chain.md).

➡️ Next: [**09 · Bitcoin Contrast**](09-bitcoin-contrast.md) — why none of this is possible on Bitcoin's model.
