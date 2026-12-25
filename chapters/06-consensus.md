# 06 · Consensus: PoW vs PoS

> Who is allowed to add the next block, and how do we make that block **irreversible**? Ethereum answers with **Proof of Stake**. This chapter contrasts it with Proof of Work and details the machinery.

---

## PoW vs PoS at a glance

| | **Proof of Work** | **Proof of Stake** |
|---|---|---|
| Security from | **energy** | **economic stake** |
| To attack | 51% of global hash power = hardware + electricity | enough ETH to control the network |
| Cost of attacking | external (buy machines + power) | **internal** — the ETH you'd need loses its value if you attack |
| Waste | massive; hardware arms race; geographic centralization | minimal |

```mermaid
flowchart LR
    subgraph PoW
      E[Burn energy] --> H[Most hash power wins]
      H --> X[Attack = outspend the world on hardware]
    end
    subgraph PoS
      S[Lock 32 to 2048 ETH] --> V[Honest → rewards]
      V --> Y[Attack = destroy value of your own stake]
    end
```

**PoS attack is self-defeating:** buying enough ETH to control the network destroys the value of that very ETH, and provable misbehavior gets it **slashed**.

**How much can one validator stake?** At least **32 ETH** to activate. Until Pectra (May 2025) 32 ETH was also the most that counted; [EIP-7251](https://eips.ethereum.org/EIPS/eip-7251) raised that ceiling to **2048 ETH** for validators that opt in to *compounding* (`0x02`) withdrawal credentials. Large operators can merge many validators into one, which means fewer signatures for the network to carry each epoch.

---

## Validator selection — RANDAO

Each **slot** (12 seconds), a proposer is selected via **RANDAO**:

- Each block's proposer contributes by **signing the current epoch number** with its BLS key. Nobody else can produce that value, and anyone can check it.
- The **hash** of each reveal is **XOR'd** into a shared random seed.
- Not perfectly unbiasable — the last revealer sees others' values first — but **grinding attacks are expensive** (you'd have to forgo rewards by withholding, for marginal influence).

---

## Slashing

| Offense | Consequence |
|---|---|
| **Double-sign** (propose two blocks for one slot) | slashed |
| **Conflicting attestations** (two votes for one target epoch, or one vote that surrounds another) | slashed |

The penalty is **proportional to how many validators are slashed simultaneously** (the *correlation penalty*):

The share of your stake you lose is **3× the share of all staked ETH slashed** in the same window of 8192 epochs (~36 days):

- A **lone bug** → small loss.
- A **coordinated attack** (⅓ of all stake slashed together) → lose **everything** + ejected.

> This design punishes *attacks*, not honest mistakes. The protocol assumes individual operators occasionally misconfigure; it reserves maximum punishment for the correlated behavior that only a real attack produces.

---

## Finality — two gadgets working together

Ethereum separates **"how the chain moves forward"** from **"what becomes irreversible."**

### LMD-GHOST — fork choice (real-time)

*Latest Message Driven — Greediest Heaviest Observed SubTree.* The current chain tip is the **subtree with the most recent attestation weight**. This is how the **live chain advances**, slot by slot.

### Casper FFG — finality gadget

*Friendly Finality Gadget.* Every **32 slots = 1 epoch**. Validators vote to **justify**, then **finalize**, checkpoints.

- Once a checkpoint is finalized — **⅔ supermajority over 2 consecutive epochs** — it is **irreversible**.
- Reverting finalized state would require **slashing ⅓ of all staked ETH** (billions of dollars, provably destroyed).

```mermaid
flowchart LR
    T[Chain tip<br/>LMD-GHOST] -->|~2 epochs behind| J[Justified checkpoint]
    J -->|2nd epoch ⅔ vote| F[Finalized<br/>irreversible]
```

- **Finality lags ~2 epochs (~12–15 min)** behind the chain tip. The tip is *probabilistic*; finalized checkpoints are *economically final*.

---

## Participation cliff — the inactivity leak

Below **⅔ participation** the chain stops finalizing. After **more than 4 epochs** without finality (~26 minutes), the **inactivity leak** kicks in: offline validators lose stake at a **growing rate**, and even the online ones earn no attestation rewards, until enough exit to restore a ⅔ majority among those remaining.

> This is the protocol's self-healing mechanism. If half the validators vanish (a partition, an outage), the chain can't finalize — so it gradually drains the absent ones until the active set is once again a ⅔ supermajority and finality resumes. Liveness is recovered by *making absence expensive*.

---

## Key takeaways

- **PoS** swaps external energy cost for internal, slashable stake — attacks become economically self-defeating.
- **RANDAO** picks proposers; **slashing** with a correlation penalty punishes attacks far harder than mistakes.
- **LMD-GHOST** advances the tip; **Casper FFG** finalizes checkpoints (⅔ over 2 epochs, ~12–15 min). The **inactivity leak** restores finality after mass downtime.

> **Upgrade facts last checked 25 December 2026**, with Pectra (7 May 2025) and Fusaka (3 December 2025) live on mainnet. Sources: [EIP-7251](https://eips.ethereum.org/EIPS/eip-7251), [Electra consensus spec](https://github.com/ethereum/consensus-specs/blob/master/specs/electra/beacon-chain.md). Slashing and leak constants: [Bellatrix](https://github.com/ethereum/consensus-specs/blob/master/specs/bellatrix/beacon-chain.md), [phase 0](https://github.com/ethereum/consensus-specs/blob/master/specs/phase0/beacon-chain.md).

➡️ Next: [**07 · Block Lifecycle**](07-block-lifecycle.md) — these pieces in motion, one block at a time.
