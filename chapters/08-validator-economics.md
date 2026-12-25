# 08 · Validator Economics

> Step 7 of the block lifecycle ([Chapter 07](07-block-lifecycle.md)) is "rewards distributed." This chapter is the math behind it: where validator yield comes from, why it shrinks as more ETH stakes, and how MEV changes the picture.

---

## The base reward formula

```
base_reward = effective_balance × BASE_REWARD_FACTOR / sqrt(total_active_stake)     (per epoch, amounts in Gwei)
```

- `BASE_REWARD_FACTOR = 64` ([protocol constant](https://github.com/ethereum/consensus-specs/blob/master/specs/phase0/beacon-chain.md)). The spec works in whole 1 ETH steps of `effective_balance` and rounds down ([Altair `get_base_reward`](https://github.com/ethereum/consensus-specs/blob/master/specs/altair/beacon-chain.md)).
- **Example:** 32 ETH staked, 32M ETH in total → about **11,400 Gwei per epoch**. With 82,000 epochs a year that is about 0.94 ETH, or **2.9%**, the most a validator earns on average from protocol rewards at that total.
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

## Where the base reward goes

The base reward is split by fixed weights out of 64. Most of it pays for the three votes in an attestation ([Chapter 07](07-block-lifecycle.md#what-a-committee-attestation-actually-votes-on)):

| Component | Weight | Share | Notes |
|---|---|---|---|
| **Target vote** | 26 | ~41% | the largest — finality-relevant |
| **Source vote** | 14 | ~22% | the checkpoint being built from |
| **Head vote** | 14 | ~22% | the current chain tip |
| **Proposer** | 8 | 12.5% | highly variable — you only earn it when *selected* to propose |
| **Sync committee** | 2 | ~3% | rare — only while you serve on the 512-member sync committee |

**Timeliness** decides which votes pay: **head** only if included in the very next slot, **source** within 5 slots, **target** whenever it is included. A missed or wrong source or target vote **costs** you the amount it would have earned at full participation; a missed head vote costs nothing extra.

---

## Proposer reward

When you're selected to propose (rare — and the chance is proportional to your `effective_balance`, so a 2048 ETH validator is picked 64 times as often as a 32 ETH one):

- **~1/8 of the committee's base rewards**, plus
- **all priority tips** from the transactions you include.

Recall EIP-1559 ([Chapter 05](05-transactions.md#eip-1559-fee-model)): the **base fee is burned**, so it never reaches the proposer — only the **tips** do.

---

## APR in practice

The base reward formula sets the protocol part of the yield. At **32M ETH staked** it comes to at most **~2.9%** a year. Because of the square root, a quarter of that stake would earn **twice** the rate, which is why yields were higher when fewer validators had joined.

**Tips and MEV come on top**, and only when you propose a block. They vary from block to block, and no protocol formula sets them. **MEV-Boost** lets proposers take bids for their block from specialized builders, who assemble it to capture arbitrage, liquidations and similar profits ([ethereum.org on PBS](https://ethereum.org/roadmap/pbs/)).

---

## Participation cliff

Below **⅔ participation**, the **inactivity leak** ([Chapter 06](06-consensus.md#participation-cliff--the-inactivity-leak)) takes over once the chain has gone more than 4 epochs without finality: offline validators are **penalized at a growing rate**, and online ones earn **no attestation rewards**, until the ⅔ majority is restored. Rewards assume a healthy, mostly-online validator set.

---

## Slashing — the downside

**Double-signing** or **equivocation** → lose a portion of your stake + get **ejected**. The immediate penalty is **1/4096 of `effective_balance`** ([Electra spec](https://github.com/ethereum/consensus-specs/blob/master/specs/electra/beacon-chain.md)): about 0.008 ETH on 32 ETH, 0.5 ETH on 2048 ETH. A second penalty scales with how many validators are slashed *at the same time* ([Chapter 06](06-consensus.md#slashing)) — a coordinated attack can cost the entire stake.

---

## Key takeaways

- Base reward = `effective_balance × 64 / sqrt(total_stake)` per epoch, in Gwei — shrinks **~30% per doubling** of total stake, not 50%.
- A validator needs **32 ETH** to start and, with compounding credentials, can stake up to **2048 ETH** (EIP-7251). Rewards, proposal odds and slashing all scale with that balance.
- It splits **target 41% / source 22% / head 22% / proposer 12.5% / sync committee 3%**, with votes gated on **timeliness**.
- Proposers also collect **tips** (base fee is burned). Protocol rewards are **~2.9%** a year at 32M ETH staked; tips and MEV add a variable amount. Below ⅔ participation, rewards stop and offline validators **bleed stake**.

> **Upgrade facts last checked 25 December 2026**, with Pectra (7 May 2025) and Fusaka (3 December 2025) live on mainnet. Sources: [EIP-7251](https://eips.ethereum.org/EIPS/eip-7251), [Electra consensus spec](https://github.com/ethereum/consensus-specs/blob/master/specs/electra/beacon-chain.md). Reward weights and timeliness: [Altair](https://github.com/ethereum/consensus-specs/blob/master/specs/altair/beacon-chain.md), [Deneb](https://github.com/ethereum/consensus-specs/blob/master/specs/deneb/beacon-chain.md).

➡️ Next: [**09 · Bitcoin Contrast**](09-bitcoin-contrast.md) — why none of this is possible on Bitcoin's model.
