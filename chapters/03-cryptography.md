# 03 · Cryptography Primitives

> Two families of primitive hold Ethereum together: **hashes** (Keccak-256) for addressing and integrity, and **signatures** (ECDSA for transactions, BLS for consensus aggregation).

---

## Keccak-256 — the hash function

Ethereum's hash function, a close cousin of SHA-3. It shows up everywhere:

- keying **every MPT node**
- deriving **addresses** from public keys
- hashing **transactions** for signing
- **block hashes**

Same guarantees as any cryptographic hash:

- **Deterministic** — same input → same output, always.
- **One-way** — infeasible to invert.
- **Collision-resistant** — infeasible to find two inputs with the same output.

---

## Private / public key pairs

| Thing | What it is |
|---|---|
| **Private key** | a random **256-bit number** |
| **Public key** | `private_key × G`, where `G` is a fixed generator point on the elliptic curve **secp256k1** |
| **Address** | last **20 bytes** of `keccak256(public_key)` |

`×` is **elliptic-curve point multiplication** — easy to compute forward, infeasible to reverse (the **discrete log problem**). This asymmetry is the whole game.

> **No registration, no central authority.** An Ethereum account is just a number you picked at random; the address is pure math derived from it. Compare this to a bank, where an account only exists because an institution's database says it does.

---

## ECDSA — signing transactions

```
signature (r, s, v) = sign(private_key, keccak256(transaction))
recovered_address   = ecrecover(keccak256(transaction), r, s, v)
```

The verifier doesn't need your public key in advance. `ecrecover` **recovers the public key** that must have produced this signature over this message, derives the address from it, and checks it matches the claimed sender.

- The private key is **never revealed**.
- You **can't forge** a signature without the private key.
- `v` is the *recovery id* — the extra bit that lets `ecrecover` pick the right one of the candidate public keys.

---

## BLS — signatures that aggregate

### The problem ECDSA hits at scale

One validator in 32 attests in every slot, split into committees of at least 128 ([Chapter 07](07-block-lifecycle.md)). With ECDSA each committee alone means **128 or more independent signatures** to carry and verify. At ~1M validators, that does not scale.

### Boneh–Lynn–Shacham

BLS signatures support **aggregation**:

```
sig1 = BLS_sign(privkey1, msg)
sig2 = BLS_sign(privkey2, msg)
sig3 = BLS_sign(privkey3, msg)

agg_sig = sig1 + sig2 + sig3      # elliptic-curve point addition — same size as ONE sig
```

<p align="center">
  <img src="../assets/bls-aggregation.svg" alt="BLS signatures aggregating into a single point" width="660">
</p>

- **Verification is one operation regardless of N signers.** The block carries one aggregate signature + a **bitfield** of who signed.
- When everyone signs the **same message** (block hash + checkpoint), aggregation is trivial and the block header stays small no matter the committee size.

### Trade-off

BLS key generation and signing are **slower** than ECDSA, and it uses a pairing-friendly curve (**BLS12-381**). Worth it precisely where you're folding hundreds of signatures into one — i.e. attestation aggregation.

> **Why two different signature schemes?** Transactions are signed by one person and verified in isolation → ECDSA is fine and battle-tested. Attestations are signed by thousands and verified together → BLS's aggregation is essential. Right tool, right layer.

---

## Key takeaways

- **Keccak-256** addresses and fingerprints everything.
- **secp256k1 + ECDSA**: your address is the last 20 bytes of `keccak256(privkey × G)`; `ecrecover` proves authorship without exposing the key.
- **BLS12-381 + BLS**: signatures add up into one point so consensus can verify thousands of attestations at once.

➡️ Next: [**04 · Accounts & State**](04-accounts-and-state.md) — what those addresses actually point to.
