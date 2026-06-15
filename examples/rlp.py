#!/usr/bin/env python3
"""
RLP (Recursive Length Prefix) encode/decode (referenced throughout Part I).

RLP is Ethereum's canonical serialization for everything that gets hashed:
transactions, MPT nodes, block headers. It encodes just two things — byte
strings and (recursively) lists of items — which is all the trie and the wire
format need.

Pure Python, no dependencies.

    python3 rlp.py
"""


def _encode_length(length: int, offset: int) -> bytes:
    if length < 56:
        return bytes([offset + length])
    len_bytes = length.to_bytes((length.bit_length() + 7) // 8, "big")
    return bytes([offset + 55 + len(len_bytes)]) + len_bytes


def encode(item) -> bytes:
    if isinstance(item, (bytes, bytearray)):
        item = bytes(item)
        # single byte < 0x80 is its own encoding
        if len(item) == 1 and item[0] < 0x80:
            return item
        return _encode_length(len(item), 0x80) + item
    if isinstance(item, list):
        payload = b"".join(encode(x) for x in item)
        return _encode_length(len(payload), 0xC0) + payload
    raise TypeError(f"RLP can only encode bytes or lists, got {type(item)}")


def _decode_length(data: bytes):
    """Return (is_list, payload_offset, payload_length)."""
    first = data[0]
    if first < 0x80:
        return (False, 0, 1)              # single byte, itself
    if first < 0xB8:
        return (False, 1, first - 0x80)   # short string
    if first < 0xC0:
        n = first - 0xB7                  # long string
        return (False, 1 + n, int.from_bytes(data[1:1 + n], "big"))
    if first < 0xF8:
        return (True, 1, first - 0xC0)    # short list
    n = first - 0xF7                      # long list
    return (True, 1 + n, int.from_bytes(data[1:1 + n], "big"))


def decode(data: bytes):
    item, rest = _decode_item(data)
    if rest:
        raise ValueError("trailing bytes after RLP item")
    return item


def _decode_item(data: bytes):
    is_list, off, length = _decode_length(data)
    body = data[off:off + length]
    rest = data[off + length:]
    if not is_list:
        return (body, rest)
    items = []
    while body:
        item, body = _decode_item(body)
        items.append(item)
    return (items, rest)


if __name__ == "__main__":
    cases = [
        b"dog",                                   # short string
        b"",                                      # empty string
        b"\x0f",                                  # single byte
        [b"cat", b"dog"],                         # list of strings
        [b"a" * 60],                              # long string inside a list
        [b"", [b"nested", [b"deep"]]],            # nested lists
    ]
    ok = True
    for c in cases:
        enc = encode(c)
        dec = decode(enc)
        round_trips = dec == c
        ok &= round_trips
        print(f"  {str(c):<34} -> {enc.hex():<28} -> {'round-trips' if round_trips else 'MISMATCH'}")

    # Known vector: RLP("dog") = 0x83646f67
    vector_ok = encode(b"dog").hex() == "83646f67"
    ok &= vector_ok
    print(f"\n  known vector RLP('dog') == 0x83646f67: {vector_ok}")
    print("\nAll checks passed." if ok else "\nSOME CHECKS FAILED.")
    raise SystemExit(0 if ok else 1)
