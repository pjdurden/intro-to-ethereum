# Examples — run the theory

Small, **dependency-free, pure-Python** programs that implement the core ideas from the chapters. Each one **self-tests against a known vector** when run directly, so you can confirm it actually works — not just that it runs.

> Educational implementations: readable over fast, and **not** constant-time or side-channel safe. Never use them with real keys or in production — reach for a vetted library ([`pycryptodome`](https://pypi.org/project/pycryptodome/), [`eth-account`](https://pypi.org/project/eth-account/), [`coincurve`](https://pypi.org/project/coincurve/)).

## Requirements

Python **3.8+** (uses `pow(x, -1, m)` for modular inverse). No `pip install` needed.

## The programs

| File | What it does | Chapter |
|---|---|---|
| [`keccak256.py`](keccak256.py) | Keccak-256 from scratch (original 0x01 padding, not NIST SHA3) | [03](../chapters/03-cryptography.md) |
| [`address_from_key.py`](address_from_key.py) | secp256k1 + EIP-55 → derive an Ethereum address from a private key | [03](../chapters/03-cryptography.md) |
| [`merkle_proof.py`](merkle_proof.py) | Build a Merkle tree, make a proof, verify it, reject a tampered leaf | [02](../chapters/02-merkle-and-mpt.md) |
| [`rlp.py`](rlp.py) | RLP encode/decode — Ethereum's canonical serialization | Part I |

## Run them

```bash
cd examples

python3 keccak256.py        # → keccak256("") = c5d2460186f7233c...85a470  ✓
python3 address_from_key.py # → privkey 1 → 0x7E5F4552091A69125d5DfCb7b8C2659029395Bdf  ✓
python3 merkle_proof.py     # → builds a tree, verifies every leaf's proof  ✓
python3 rlp.py              # → RLP("dog") == 0x83646f67, round-trips nested lists  ✓
```

Each exits `0` on success and `1` on failure, so CI can run them as tests.

> **Try this:** `address_from_key.py` reuses `keccak256.py` directly — change the private key and watch the address change. That two-file chain (`privkey × G → keccak → last 20 bytes`) is the entirety of how an Ethereum account comes into existence ([Chapter 03](../chapters/03-cryptography.md)).
