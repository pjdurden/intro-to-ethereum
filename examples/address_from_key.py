#!/usr/bin/env python3
"""
Private key -> public key -> Ethereum address (Chapter 03).

Implements secp256k1 point multiplication and EIP-55 checksumming from scratch,
reusing the local keccak256. Pure Python, no dependencies.

    address = last 20 bytes of keccak256( public_key.x || public_key.y )

Educational only — not constant-time, not safe for real keys.

Run directly to verify against a known vector (privkey = 1):
    python3 address_from_key.py
"""

from keccak256 import keccak256

# secp256k1 domain parameters
_P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
_GX = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
_GY = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8


def _inv(x, m):
    return pow(x, -1, m)  # Python 3.8+ modular inverse


def _point_add(p, q):
    if p is None:
        return q
    if q is None:
        return p
    (x1, y1), (x2, y2) = p, q
    if x1 == x2 and (y1 + y2) % _P == 0:
        return None  # point at infinity
    if p == q:
        m = (3 * x1 * x1) * _inv(2 * y1, _P) % _P
    else:
        m = (y2 - y1) * _inv(x2 - x1, _P) % _P
    x3 = (m * m - x1 - x2) % _P
    y3 = (m * (x1 - x3) - y1) % _P
    return (x3, y3)


def _scalar_mul(k, point):
    """Double-and-add."""
    result = None
    addend = point
    while k:
        if k & 1:
            result = _point_add(result, addend)
        addend = _point_add(addend, addend)
        k >>= 1
    return result


def private_to_public(priv: int) -> tuple:
    if not (1 <= priv < _N):
        raise ValueError("private key out of range [1, n-1]")
    return _scalar_mul(priv, (_GX, _GY))


def public_to_address(pub: tuple) -> str:
    x, y = pub
    pub_bytes = x.to_bytes(32, "big") + y.to_bytes(32, "big")
    return "0x" + keccak256(pub_bytes)[-20:].hex()


def to_checksum(addr: str) -> str:
    """EIP-55: mixed-case checksum encoding."""
    h = addr.lower().replace("0x", "")
    digest = keccak256(h.encode()).hex()
    out = "0x"
    for ch, d in zip(h, digest):
        out += ch.upper() if (ch.isalpha() and int(d, 16) >= 8) else ch
    return out


if __name__ == "__main__":
    # Known vector: private key 1 -> address 0x7E5F4552091A69125d5DfCb7b8C2659029395Bdf
    priv = 1
    pub = private_to_public(priv)
    addr = public_to_address(pub)
    checksummed = to_checksum(addr)

    print(f"private key : {priv:#066x}")
    print(f"public  key : x={pub[0]:#066x}")
    print(f"              y={pub[1]:#066x}")
    print(f"address     : {checksummed}")

    expected = "0x7E5F4552091A69125d5DfCb7b8C2659029395Bdf"
    ok = checksummed == expected
    print(f"\nexpected    : {expected}")
    print("ok — matches known vector." if ok else "FAIL — does not match.")
    raise SystemExit(0 if ok else 1)
