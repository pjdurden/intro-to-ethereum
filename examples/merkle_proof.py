#!/usr/bin/env python3
"""
Build a Merkle tree, generate a proof, and verify it (Chapter 02).

This is the *binary Merkle tree* of Chapter 02 (position-addressed), not the
full Merkle Patricia Trie — but the proof idea is identical: ship the sibling
hashes along the path, recompute upward, check the root.

Uses the local keccak256. Pure Python, no dependencies.

    python3 merkle_proof.py
"""

from keccak256 import keccak256


def _hash_pair(a: bytes, b: bytes) -> bytes:
    return keccak256(a + b)


def build_tree(leaves: list) -> list:
    """Return list of levels, level[0] = leaf hashes, last level = [root]."""
    level = [keccak256(x) for x in leaves]
    levels = [level]
    while len(level) > 1:
        if len(level) % 2 == 1:        # duplicate last if odd
            level = level + [level[-1]]
        level = [_hash_pair(level[i], level[i + 1]) for i in range(0, len(level), 2)]
        levels.append(level)
    return levels


def make_proof(levels: list, index: int) -> list:
    """List of (sibling_hash, is_right) from leaf up to (not including) root."""
    proof = []
    for level in levels[:-1]:
        if index % 2 == 0:                       # we're the left child
            sib = level[index + 1] if index + 1 < len(level) else level[index]
            proof.append((sib, True))            # sibling is on the right
        else:                                     # we're the right child
            proof.append((level[index - 1], False))  # sibling is on the left
        index //= 2
    return proof


def verify_proof(leaf: bytes, proof: list, root: bytes) -> bool:
    h = keccak256(leaf)
    for sib, sib_is_right in proof:
        h = _hash_pair(h, sib) if sib_is_right else _hash_pair(sib, h)
    return h == root


if __name__ == "__main__":
    leaves = [f"tx-{i}".encode() for i in range(6)]
    levels = build_tree(leaves)
    root = levels[-1][0]
    print(f"{len(leaves)} leaves, root = {root.hex()}\n")

    all_ok = True
    for idx in range(len(leaves)):
        proof = make_proof(levels, idx)
        good = verify_proof(leaves[idx], proof, root)
        all_ok &= good
        print(f"  leaf {idx} ({leaves[idx].decode():>5}): proof of {len(proof)} hashes -> {'valid' if good else 'INVALID'}")

    # A tampered leaf must fail against the same proof.
    tampered = verify_proof(b"tx-FAKE", make_proof(levels, 0), root)
    print(f"\n  tampered leaf rejected: {not tampered}")
    all_ok &= (not tampered)

    print("\nAll checks passed." if all_ok else "\nSOME CHECKS FAILED.")
    raise SystemExit(0 if all_ok else 1)
