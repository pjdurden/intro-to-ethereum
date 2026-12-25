<p align="center">
  <img src="assets/banner.svg" alt="Intro to Ethereum" width="760">
</p>

<p align="center">
  <em>How Ethereum actually works — the L1, and the rollups that scale it — built from first principles, with diagrams that move.</em>
</p>

<p align="center">
  <a href="#the-path">Learning path</a> ·
  <a href="#chapters">Chapters</a> ·
  <a href="#watch-it-move">Animations</a> ·
  <a href="#run-the-theory">Examples</a> ·
  <a href="#how-to-read-this">How to read</a>
</p>

<p align="center">
  <a href="../../actions/workflows/ci.yml"><img src="../../actions/workflows/ci.yml/badge.svg" alt="CI status"></a>
</p>

---

This is a compact, opinionated reference on how Ethereum works — the data structures, cryptography, state model, transaction flow, consensus, and economics of the **Layer 1** (Part I), the **rollups / Layer 2** that scale it (Part II), and the **execution engine and state-structure frontier** underneath it all (Part III). Each chapter is self-contained, builds on the last, and comes with its own diagrams — plus a folder of [runnable, dependency-free examples](examples/) that implement the core ideas.

It's written **bottom-up**: we start with the humble trie, add hashing to get the state tree, add keys and signatures, then assemble accounts, transactions, consensus, and economics on top — then move *above* L1 to optimistic and ZK rollups, data availability, and the trust model of sequencers and bridges — and finally open the black boxes: the EVM that executes everything, and the search for a better state tree. By the end you can trace a transaction from a private key all the way to a finalized block, explain why none of it works on Bitcoin, and reason about every trust assumption a rollup makes.

> **Three parts:** **Part I — Layer 1** (01–09), **Part II — Layer 2 / Rollups** (10–15), **Part III — Under the Hood & the Frontier** (16–17).

---

## The path

```mermaid
flowchart TB
    C1["01 · Tries<br/><i>trie → radix → patricia</i>"] --> C2["02 · Merkle & MPT<br/><i>hashing + proofs</i>"]
    C2 --> C4["04 · Accounts & State<br/><i>world state, storage tries</i>"]
    C3["03 · Cryptography<br/><i>keccak, ECDSA, BLS</i>"] --> C4
    C4 --> C5["05 · Transactions<br/><i>gas, EIP-1559</i>"]
    C5 --> C6["06 · Consensus<br/><i>PoS, finality</i>"]
    C6 --> C7["07 · Block Lifecycle<br/><i>propose → finalize</i>"]
    C7 --> C8["08 · Validator Economics<br/><i>rewards, MEV</i>"]
    C8 --> C9["09 · Bitcoin Contrast<br/><i>why UTXO blocks contracts</i>"]
    C9 -.->|Part II| C10["10 · Why Scale Off-Chain<br/><i>trilemma, roadmap</i>"]
    C10 --> C11["11 · Rollup Blueprint<br/><i>execute off, settle on</i>"]
    C11 --> C12["12 · Optimistic<br/><i>fraud proofs</i>"]
    C11 --> C13["13 · ZK / Validity<br/><i>validity proofs</i>"]
    C12 --> C14["14 · Data Availability<br/><i>blobs, PeerDAS</i>"]
    C13 --> C14
    C14 --> C15["15 · Sequencers, Bridges & Trust<br/><i>escape hatches</i>"]
    C15 -.->|Part III| C16["16 · The EVM<br/><i>stack machine, gas, calls</i>"]
    C16 --> C17["17 · Verkle Trees<br/><i>small proofs, statelessness</i>"]
```

---

## Chapters

### Part I — Layer 1

| # | Chapter | What you'll learn |
|---|---|---|
| 01 | [**Tries**](chapters/01-tries.md) | Trie vs radix vs Patricia; the idea behind Ethereum's state tree |
| 02 | [**Merkle Trees & the MPT**](chapters/02-merkle-and-mpt.md) | Merkle proofs, the three MPT node types, content-addressed storage |
| 03 | [**Cryptography**](chapters/03-cryptography.md) | Keccak-256, secp256k1 + ECDSA, BLS signature aggregation |
| 04 | [**Accounts & State**](chapters/04-accounts-and-state.md) | EOAs vs contracts, EIP-7702 delegation, world-state trie, per-contract storage tries |
| 05 | [**Transactions**](chapters/05-transactions.md) | Tx fields, mempool, gas, EIP-1559, the 6-step execution order |
| 06 | [**Consensus**](chapters/06-consensus.md) | PoW vs PoS, RANDAO, slashing, LMD-GHOST + Casper FFG finality |
| 07 | [**Block Lifecycle**](chapters/07-block-lifecycle.md) | Propose → attest → aggregate → finalize → reward |
| 08 | [**Validator Economics**](chapters/08-validator-economics.md) | Base reward math, where the reward goes, APR, MEV |
| 09 | [**Bitcoin Contrast**](chapters/09-bitcoin-contrast.md) | Why the UTXO model can't hold contract state |

### Part II — Layer 2 / Rollups

| # | Chapter | What you'll learn |
|---|---|---|
| 10 | [**Why Scale Off-Chain**](chapters/10-why-scale-off-chain.md) | The scaling trilemma and the rollup-centric roadmap |
| 11 | [**The Rollup Blueprint**](chapters/11-rollup-blueprint.md) | Execute off-chain, settle on L1; what "inherits L1 security" means |
| 12 | [**Optimistic Rollups**](chapters/12-optimistic-rollups.md) | Fraud proofs, the challenge window, why withdrawals take ~7 days |
| 13 | [**ZK / Validity Rollups**](chapters/13-zk-rollups.md) | Validity proofs, SNARK vs STARK, fast finality |
| 14 | [**Data Availability**](chapters/14-data-availability.md) | Calldata → EIP-4844 blobs → PeerDAS sampling → danksharding; validiums |
| 15 | [**Sequencers, Bridges & Trust**](chapters/15-sequencers-bridges-trust.md) | Centralized sequencers, escape hatches, bridge risk |

### Part III — Under the Hood & the Frontier

| # | Chapter | What you'll learn |
|---|---|---|
| 16 | [**The EVM**](chapters/16-evm.md) | Stack machine, gas, data locations, the call model, precompiles |
| 17 | [**Verkle Trees**](chapters/17-verkle-trees.md) | Why MPT proofs are too big, vector commitments, statelessness — and why the plan moved to a binary tree |

---

## Watch it move

A few concepts are far easier to *see* than to read. These animated SVGs are embedded in their chapters and render right on GitHub:

| Animation | Concept | Chapter |
|---|---|---|
| <img src="assets/merkle-proof.svg" width="320"> | **Merkle proof** — siblings fold upward into the root | [02](chapters/02-merkle-and-mpt.md) |
| <img src="assets/patricia-split.svg" width="320"> | **Radix split** — a chunk splits at the divergence point | [01](chapters/01-tries.md) |
| <img src="assets/eip1559.svg" width="320"> | **EIP-1559** — base fee chases 50% fullness, and burns | [05](chapters/05-transactions.md) |
| <img src="assets/bls-aggregation.svg" width="320"> | **BLS aggregation** — N signatures collapse into one point | [03](chapters/03-cryptography.md) |
| <img src="assets/rollup-dataflow.svg" width="320"> | **Rollup data flow** — execute on L2, settle + post data on L1 | [11](chapters/11-rollup-blueprint.md) |
| <img src="assets/optimistic-challenge.svg" width="320"> | **Optimistic challenge window** — assume valid, allow fraud proofs | [12](chapters/12-optimistic-rollups.md) |
| <img src="assets/zk-prove-verify.svg" width="320"> | **ZK prove → verify** — a succinct proof L1 checks cheaply | [13](chapters/13-zk-rollups.md) |
| <img src="assets/blob-vs-calldata.svg" width="320"> | **EIP-4844 blobs** — cheap, temporary data with its own fee market | [14](chapters/14-data-availability.md) |
| <img src="assets/evm-execution.svg" width="320"> | **EVM execution** — a stack machine spending gas per opcode | [16](chapters/16-evm.md) |
| <img src="assets/verkle-vs-mpt.svg" width="320"> | **Verkle vs MPT** — proofs for 1,000 values shrink from ~3.5 MB to ~150 kB | [17](chapters/17-verkle-trees.md) |

> All animations are **hand-authored SVG** (MIT-licensed, no external dependencies). If your viewer doesn't animate SVG, the static frame is still a correct diagram.

### More to watch, off-site

Canonical interactive / animated visualizations worth a look (external, their own licenses):

- [ethereum.org — *Intro to Ethereum*](https://ethereum.org/en/developers/docs/) — official docs with diagrams
- [Patricia Merkle Trie spec](https://ethereum.org/en/developers/docs/data-structures-and-encoding/patricia-merkle-trie/) — the MPT, in depth
- [*Proof of Stake* visual explainers](https://ethereum.org/en/developers/docs/consensus-mechanisms/pos/) — finality and attestations
- [*Layer 2 / scaling*](https://ethereum.org/en/developers/docs/scaling/) — rollups, data availability, and the roadmap
- [L2BEAT](https://l2beat.com/) — live risk/trust comparison across real rollups

---

## Run the theory

The [`examples/`](examples/) folder has **pure-Python, dependency-free** programs that implement the core ideas — each **self-tests against a known vector** so you can confirm it really works:

| File | Implements | Chapter |
|---|---|---|
| [`keccak256.py`](examples/keccak256.py) | Keccak-256 from scratch (verifies `keccak256("") = c5d2…a470`) | [03](chapters/03-cryptography.md) |
| [`address_from_key.py`](examples/address_from_key.py) | secp256k1 + EIP-55 → address (verifies privkey `1` → `0x7E5F…95Bdf`) | [03](chapters/03-cryptography.md) |
| [`merkle_proof.py`](examples/merkle_proof.py) | Build a Merkle tree, prove a leaf, reject a tampered one | [02](chapters/02-merkle-and-mpt.md) |
| [`rlp.py`](examples/rlp.py) | RLP encode/decode (verifies `RLP("dog") = 0x83646f67`) | Part I |

```bash
cd examples && python3 address_from_key.py   # privkey × G → keccak → an Ethereum address
```

Everything is checked in [CI](.github/workflows/ci.yml): SVGs are validated, every intra-repo link is resolved (and chapter numbers checked for consistency) via [`scripts/check.py`](scripts/check.py), and the examples run as tests.

---

## How to read this

- **Linearly, first time.** Each chapter assumes the previous ones. The bottom-up order is the point.
- **As a reference, after.** Every chapter ends with a *Key takeaways* box and cross-links, so you can jump straight to "how does EIP-1559 actually work" later.
- **Cross-links are everywhere.** When a chapter leans on a concept from another, it links back — follow them when something feels unmotivated.

---

## Contributing

Corrections and clarity improvements are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). This is a living resource; if something is wrong, imprecise, or could use a better diagram, open an issue or PR.

## License

- **Prose & diagrams:** [CC BY 4.0](LICENSE) — share and adapt with attribution.
- **Code snippets & SVG source:** [MIT](LICENSE).

See [LICENSE](LICENSE) for details.
