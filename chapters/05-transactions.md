# 05 · The Transaction Lifecycle

> A transaction is the only thing that changes Ethereum's state ([Chapter 04](04-accounts-and-state.md)). This chapter follows one from signing to a new `stateRoot`.

---

## Transaction fields

```
{ nonce, to, value, data, gasLimit,
  maxFeePerGas, maxPriorityFeePerGas,   ← EIP-1559
  v, r, s }                              ← ECDSA signature
```

The `data` field tells you what kind of transaction it is:

| `data` | `to` | Meaning |
|---|---|---|
| empty | an address | plain **ETH transfer** |
| function calldata | a contract | **contract call** |
| init bytecode | empty | **contract deploy** |

---

## Mempool

A broadcast transaction **gossips peer-to-peer** and sits in every node's **pending pool** (the *mempool*). A block proposer picks from the mempool — typically **highest-fee first**, since tips are theirs to keep.

```mermaid
flowchart LR
    U[User signs tx] --> G[Gossip P2P]
    G --> M[(Mempool<br/>every node)]
    M --> P[Proposer selects<br/>highest-fee first]
    P --> B[Included in block]
```

---

## Gas

**Gas = a unit of computational work.** Each EVM opcode has a set gas price; a few, such as storage access, depend on what the transaction has already touched ([Chapter 16](16-evm.md#opcodes--gas)).

- You set a **`gasLimit`** — the maximum work you'll pay for. Since Fusaka (December 2025) one transaction can ask for at most **16,777,216 gas** (2²⁴, [EIP-7825](https://eips.ethereum.org/EIPS/eip-7825)).
- A plain ETH transfer costs **21,000 gas**, the base cost of any transaction.
- **Unused gas is refunded.**
- If execution runs out of gas, it **reverts** (state changes undone) but you **still pay** for the work done — gas is the anti-spam / halting mechanism.

---

## EIP-1559 fee model

<p align="center">
  <img src="../assets/eip1559.svg" alt="EIP-1559 base fee tracking block fullness and burning" width="660">
</p>

| Component | Who sets it | Where it goes |
|---|---|---|
| **base fee** | protocol, per block | **burned** — removed from ETH supply permanently |
| **priority fee (tip)** | you | the **proposer** — incentivizes inclusion |

- **base fee** moves with demand: **up** if the last block was **>50% full**, **down** if **<50%**. It targets 50% utilization and changes by at most **1/8 (12.5%) per block**.
- You set **`maxFeePerGas`** = a cap on total fee. The price you actually pay per gas is `effective_gas_price = min(maxFeePerGas, base_fee + maxPriorityFeePerGas)`.

> Burning the base fee is why ETH can be *deflationary* under load: heavy usage destroys more ETH than issuance creates. The tip stays as the proposer's incentive; the base fee belongs to no one.

---

## Execution order

A single transaction is processed in this exact sequence:

```mermaid
flowchart TB
    A["1 · Check balance covers gasLimit × maxFeePerGas,<br/>deduct gasLimit × effective_gas_price (upfront)"] --> B
    B["2 · Execute: EVM runs / ETH transfers"] --> C
    C["3 · Burn base_fee × gas_used"] --> D
    D["4 · Pay proposer priority_fee × gas_used"] --> E
    E["5 · Refund (gasLimit − gas_used) × effective_gas_price to sender"] --> F
    F["6 · Update state trie → new stateRoot into block header"]
```

1. **Check** that the sender's balance covers `gasLimit × maxFeePerGas` (plus any ETH sent), then **deduct** `gasLimit × effective_gas_price` **upfront**.
2. **Execute** the transaction (EVM runs, or ETH moves).
3. **Burn** `base_fee × gas_used`.
4. **Pay** the proposer `priority_fee × gas_used`.
5. **Refund** `(gasLimit − gas_used) × effective_gas_price` to the sender. Clearing storage lowers `gas_used` too, by at most **1/5** ([EIP-3529](https://eips.ethereum.org/EIPS/eip-3529)).
6. **Update** the state trie — balances, nonces, contract storage — and write the new `stateRoot` into the block header.

> Step 1 checking against the *maximum* is what guarantees the sender can always cover the work; step 5 returns whatever wasn't used. You never pay for gas you didn't burn, but you must be *able* to pay for the limit you set.

---

## Key takeaways

- A transaction's `data`/`to` shape determines transfer vs call vs deploy.
- It gossips into the **mempool**, gets picked by fee, and runs deterministically.
- **EIP-1559**: base fee (burned, demand-tracking) + tip (to proposer). Gas is escrowed upfront and refunded on unused remainder, ending in a fresh `stateRoot`.

> **Formulas and constants last checked 25 December 2026**, with Fusaka live on mainnet. Sources: [EIP-1559](https://eips.ethereum.org/EIPS/eip-1559), [EIP-3529](https://eips.ethereum.org/EIPS/eip-3529), [EIP-7825](https://eips.ethereum.org/EIPS/eip-7825).

➡️ Next: [**06 · Consensus**](06-consensus.md) — who gets to propose that block, and how it becomes irreversible.
