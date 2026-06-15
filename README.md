<p align="center">
  <img src="assets/banner.svg" alt="Intro to Ethereum" width="760">
</p>

<p align="center">
  <em>How the Ethereum L1 actually works — built from first principles, with diagrams that move.</em>
</p>

<p align="center">
  <a href="#the-path">Learning path</a> ·
  <a href="#chapters">Chapters</a> ·
  <a href="#watch-it-move">Animations</a> ·
  <a href="#how-to-read-this">How to read</a>
</p>

---

This is a compact, opinionated reference on the **Ethereum Layer 1** — the data structures, cryptography, state model, transaction flow, consensus, and economics that make it work. Each chapter is self-contained, builds on the last, and comes with its own diagrams.

It's written **bottom-up**: we start with the humble trie, add hashing to get the state tree, add keys and signatures, then assemble accounts, transactions, consensus, and the economics on top. By the last chapter you can trace a transaction from a private key all the way to a finalized, rewarded block — and explain why none of it works on Bitcoin.

> **Scope:** Layer 1 only, for now. Rollups / L2s are a planned follow-up section.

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
```

---

## Chapters

| # | Chapter | What you'll learn |
|---|---|---|
| 01 | [**Tries**](chapters/01-tries.md) | Trie vs radix vs Patricia; why Ethereum addresses state with bit-indexed trees |
| 02 | [**Merkle Trees & the MPT**](chapters/02-merkle-and-mpt.md) | Merkle proofs, the three MPT node types, content-addressed storage |
| 03 | [**Cryptography**](chapters/03-cryptography.md) | Keccak-256, secp256k1 + ECDSA, BLS signature aggregation |
| 04 | [**Accounts & State**](chapters/04-accounts-and-state.md) | EOAs vs contracts, world-state trie, per-contract storage tries |
| 05 | [**Transactions**](chapters/05-transactions.md) | Tx fields, mempool, gas, EIP-1559, the 6-step execution order |
| 06 | [**Consensus**](chapters/06-consensus.md) | PoW vs PoS, RANDAO, slashing, LMD-GHOST + Casper FFG finality |
| 07 | [**Block Lifecycle**](chapters/07-block-lifecycle.md) | Propose → attest → aggregate → finalize → reward |
| 08 | [**Validator Economics**](chapters/08-validator-economics.md) | Base reward math, the four vote components, APR, MEV |
| 09 | [**Bitcoin Contrast**](chapters/09-bitcoin-contrast.md) | Why the UTXO model can't hold contract state |

---

## Watch it move

A few concepts are far easier to *see* than to read. These animated SVGs are embedded in their chapters and render right on GitHub:

| Animation | Concept | Chapter |
|---|---|---|
| <img src="assets/merkle-proof.svg" width="320"> | **Merkle proof** — siblings fold upward into the root | [02](chapters/02-merkle-and-mpt.md) |
| <img src="assets/patricia-split.svg" width="320"> | **Radix split** — a chunk splits at the divergence point | [01](chapters/01-tries.md) |
| <img src="assets/eip1559.svg" width="320"> | **EIP-1559** — base fee chases 50% fullness, and burns | [05](chapters/05-transactions.md) |
| <img src="assets/bls-aggregation.svg" width="320"> | **BLS aggregation** — N signatures collapse into one point | [03](chapters/03-cryptography.md) |

> All animations are **hand-authored SVG** (MIT-licensed, no external dependencies). If your viewer doesn't animate SVG, the static frame is still a correct diagram.

### More to watch, off-site

Canonical interactive / animated visualizations worth a look (external, their own licenses):

- [ethereum.org — *Intro to Ethereum*](https://ethereum.org/en/developers/docs/) — official docs with diagrams
- [Patricia Merkle Trie spec](https://ethereum.org/en/developers/docs/data-structures-and-encoding/patricia-merkle-trie/) — the MPT, in depth
- [*Proof of Stake* visual explainers](https://ethereum.org/en/developers/docs/consensus-mechanisms/pos/) — finality and attestations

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
