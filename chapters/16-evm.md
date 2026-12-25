# 16 · The EVM

> *Part III opens the black boxes.* Chapter 05 said "the EVM runs" and moved on. This chapter is what that actually means: the **Ethereum Virtual Machine** — the stack-based, gas-metered, deterministic computer that every node runs in lockstep.

---

## What the EVM is

A **virtual machine**: a single, global, deterministic computer whose state is the world state ([Chapter 04](04-accounts-and-state.md)). Every validator runs an identical copy and **must arrive at the exact same result** ([Chapter 07](07-block-lifecycle.md)) — so the EVM has **no randomness, no clock, no network or disk I/O**. Its only inputs are the transaction and the current state.

- **Stack-based** — operands live on a stack, not in registers.
- **256-bit words** — the native word size is 32 bytes, sized to hold a Keccak-256 hash or an address ([Chapter 03](03-cryptography.md)).
- **Quasi-Turing-complete** — it *can* loop and branch, but **gas** bounds total work, so it always halts ([Chapter 09](09-bitcoin-contrast.md#bitcoin-script--limited-by-design)).

<p align="center">
  <img src="../assets/evm-execution.svg" alt="EVM executing PUSH/PUSH/ADD on a stack while gas decreases" width="700">
</p>

---

## The four data locations

Where bytes live matters enormously — for both semantics and gas:

| Location | Lifetime | Cost | Notes |
|---|---|---|---|
| **Stack** | per call | cheapest | max **1024** deep, 256-bit words; operands push/pop here |
| **Memory** | per call (volatile) | cheap, grows | byte-addressed scratchpad; cleared when the call returns; **expansion costs gas quadratically** |
| **Storage** | **persistent** | **expensive** | the contract's own MPT ([Chapter 04](04-accounts-and-state.md)); `SLOAD`/`SSTORE` are the priciest common ops because they change permanent on-chain state |
| **Calldata** | per call (read-only) | cheap | the input the caller sent; immutable |

> The gas hierarchy is a map of what's *physically expensive for the network*: touching the stack is free-ish, scribbling in volatile memory is cheap, but **writing storage burdens every node forever**, so it costs the most.

---

## Opcodes & gas

Execution is a loop over **bytecode**, one opcode at a time, driven by a **program counter**:

- Each opcode has a **set gas cost** — `ADD` is 3, `MUL` is 5, and `keccak256` is 30 plus 6 per 32-byte word.
- Storage costs depend on whether the transaction has already touched the slot ([EIP-2929](https://eips.ethereum.org/EIPS/eip-2929)): `SLOAD` is **2,100** the first time and **100** after that; `SSTORE` runs from **100** up to **22,100** for writing a new value into an untouched empty slot.
- Gas is deducted as you go ([Chapter 05](05-transactions.md#gas)). Run out → **out-of-gas revert**.
- The machine **halts** on `STOP`, `RETURN`, `REVERT`, or out-of-gas.

```mermaid
flowchart LR
    PC[Program counter] --> F[Fetch opcode]
    F --> G{enough gas?}
    G -->|no| OOG[Out of gas → REVERT]
    G -->|yes| E[Execute · pop/push stack]
    E --> H{halt opcode?}
    H -->|no| PC
    H -->|STOP/RETURN| Done[Return data]
    H -->|REVERT| Undo[Undo state · keep gas spent]
```

> Gas isn't just a fee — it's the **halting mechanism**. A Turing-complete machine can loop forever; metering every step and capping the total is what makes "run arbitrary code on a shared computer" safe. Bitcoin avoided the problem by forbidding loops ([Chapter 09](09-bitcoin-contrast.md)); Ethereum priced them.

---

## The message-call model

Contracts call other contracts via **messages**, each opening a new **call frame** (its own stack, memory, gas allowance):

| Opcode | Whose code runs | Whose storage | Use |
|---|---|---|---|
| `CALL` | callee's | **callee's** | normal contract-to-contract call, can send ETH |
| `DELEGATECALL` | callee's | **caller's** | run library/logic code *in your own storage* — the basis of **upgradeable proxies** |
| `STATICCALL` | callee's | callee's (read-only) | call with a guarantee of no state changes |

`DELEGATECALL` is the subtle, powerful one: the called code executes as if it were the caller's, mutating the **caller's** storage. Proxy patterns (and several famous bugs) live here.

---

## Contract creation

- **`CREATE`** — new address is the last 20 bytes of `keccak256(rlp([sender, nonce]))` ([Chapter 04](04-accounts-and-state.md)).
- **`CREATE2`** — address is the last 20 bytes of `keccak256(0xff ++ sender ++ salt ++ keccak256(init_code))` ([EIP-1014](https://eips.ethereum.org/EIPS/eip-1014)), so it's **predictable before deployment** (useful for counterfactual / state-channel patterns).

In both, the **init code runs once and returns the runtime bytecode**, which is what gets stored at the new address (`codeHash`).

---

## Reverts are atomic

If execution hits `REVERT` (or runs out of gas), **all state changes in that call frame are undone** — balances, storage, the lot — as if it never ran. But the **gas already burned is not refunded**: you pay for the computation even when it fails. This atomicity is why a failed transaction can't leave a contract half-updated.

---

## Precompiles

Some operations are too expensive to express in opcodes, so the EVM exposes them as **precompiled contracts** at fixed addresses — native code, cheap gas:

- **`ecrecover`** — ECDSA public-key recovery ([Chapter 03](03-cryptography.md#ecdsa--signing-transactions)), at address `0x01`.
- **`sha256`**, **`ripemd160`**, **`modexp`**, **identity**.
- **`P256VERIFY`** — signature checks on the secp256r1 curve, at address `0x100`, since Fusaka ([EIP-7951](https://eips.ethereum.org/EIPS/eip-7951)).
- **BLS12-381** ops (since Pectra, [EIP-2537](https://eips.ethereum.org/EIPS/eip-2537)) and the **KZG point-evaluation** precompile that lets contracts verify blob commitments ([Chapter 14](14-data-availability.md)).

> Precompiles are the EVM's escape hatch for heavy cryptography: rather than make you pay opcode-by-opcode to verify a signature, the protocol bakes it in as one cheap call.

---

## Key takeaways

- The EVM is a **deterministic, stack-based, 256-bit** virtual machine — no I/O, no randomness — so every node reproduces the same result.
- Data lives in **stack / memory / storage / calldata**, and **gas cost tracks real network burden** (storage writes are the expensive ones); gas also **bounds execution so it halts**.
- **`CALL`/`DELEGATECALL`/`STATICCALL`** define the call model (delegatecall = others' code, your storage); **reverts are atomic** but still cost gas; **precompiles** expose heavy crypto cheaply.

> **Formulas and constants last checked 25 December 2026**, with Fusaka live on mainnet. Sources: [EIP-2929](https://eips.ethereum.org/EIPS/eip-2929), [EIP-1014](https://eips.ethereum.org/EIPS/eip-1014), [Osaka gas table](https://github.com/ethereum/execution-specs/blob/master/src/ethereum/forks/osaka/vm/gas.py).

➡️ Next: [**17 · Verkle Trees**](17-verkle-trees.md) — how Ethereum plans to shrink the state proofs from [Chapter 02](02-merkle-and-mpt.md).
