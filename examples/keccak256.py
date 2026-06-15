#!/usr/bin/env python3
"""
Keccak-256 from scratch — Ethereum's hash function (Chapter 03).

This is the *original* Keccak (0x01 padding), NOT NIST SHA3-256 (0x06 padding).
That one-byte difference is why `keccak256("")` and `sha3_256("")` disagree.

Pure Python, no dependencies. Educational, not constant-time — never use this
for anything real; use a vetted library.

Run directly to verify against known test vectors:
    python3 keccak256.py
"""

# Keccak-f[1600] round constants
_RC = [
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
    0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
    0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
    0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
    0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
]
# Rotation offsets for the rho step, indexed [x][y]
_ROT = [
    [0, 36, 3, 41, 18], [1, 44, 10, 45, 2], [62, 6, 43, 15, 61],
    [28, 55, 25, 21, 56], [27, 20, 39, 8, 14],
]
_MASK = (1 << 64) - 1


def _rotl(x, n):
    return ((x << n) | (x >> (64 - n))) & _MASK


def _keccak_f(state):
    """In-place Keccak-f[1600] permutation on a 5x5 array of 64-bit lanes."""
    for rnd in range(24):
        # theta
        c = [state[x][0] ^ state[x][1] ^ state[x][2] ^ state[x][3] ^ state[x][4] for x in range(5)]
        d = [c[(x - 1) % 5] ^ _rotl(c[(x + 1) % 5], 1) for x in range(5)]
        for x in range(5):
            for y in range(5):
                state[x][y] ^= d[x]
        # rho + pi
        b = [[0] * 5 for _ in range(5)]
        for x in range(5):
            for y in range(5):
                b[y][(2 * x + 3 * y) % 5] = _rotl(state[x][y], _ROT[x][y])
        # chi
        for x in range(5):
            for y in range(5):
                state[x][y] = b[x][y] ^ ((~b[(x + 1) % 5][y]) & b[(x + 2) % 5][y])
        # iota
        state[0][0] ^= _RC[rnd]
    return state


def keccak256(message: bytes) -> bytes:
    rate = 136  # bytes absorbed per block: (1600 - 2*256) / 8
    # pad10*1 with Keccak domain byte 0x01
    msg = bytearray(message)
    msg.append(0x01)
    while len(msg) % rate != 0:
        msg.append(0x00)
    msg[-1] ^= 0x80

    state = [[0] * 5 for _ in range(5)]
    for off in range(0, len(msg), rate):
        block = msg[off:off + rate]
        for i in range(rate // 8):
            lane = int.from_bytes(block[i * 8:i * 8 + 8], "little")
            state[i % 5][i // 5] ^= lane
        _keccak_f(state)

    out = bytearray()
    while len(out) < 32:
        for y in range(5):
            for x in range(5):
                out += state[x][y].to_bytes(8, "little")
                if len(out) >= 32:
                    break
            if len(out) >= 32:
                break
        if len(out) < 32:
            _keccak_f(state)
    return bytes(out[:32])


if __name__ == "__main__":
    vectors = {
        b"": "c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470",
        b"abc": "4e03657aea45a94fc7d47ba826c8d667c0d1e6e33a64a036ec44f58fa12d6c45",
        b"hello": "1c8aff950685c2ed4bc3174f3472287b56d9517b9c948127319a09a7a36deac8",
    }
    ok = True
    for msg, expected in vectors.items():
        got = keccak256(msg).hex()
        status = "ok" if got == expected else "FAIL"
        if got != expected:
            ok = False
        print(f"[{status}] keccak256({msg!r:>8}) = {got}")
    print("\nAll vectors passed." if ok else "\nSOME VECTORS FAILED.")
    raise SystemExit(0 if ok else 1)
