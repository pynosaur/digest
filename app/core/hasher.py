#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

"""Cryptographic checksums of byte streams."""

import hashlib
import hmac
from typing import BinaryIO

BLOCK = 65536

ALGORITHMS = (
    "md5",
    "sha1",
    "sha224",
    "sha256",
    "sha384",
    "sha512",
    "sha3_256",
    "sha3_512",
    "blake2b",
    "blake2s",
)


def hash_stream(stream: BinaryIO, algorithm: str = "sha256") -> str:
    """Return the hex digest of a binary stream, read block by block."""
    if algorithm not in ALGORITHMS:
        raise ValueError(
            f"unknown algorithm '{algorithm}' "
            f"(choose from: {', '.join(ALGORITHMS)})"
        )
    hasher = hashlib.new(algorithm)
    for block in iter(lambda: stream.read(BLOCK), b""):
        hasher.update(block)
    return hasher.hexdigest()


def matches(actual: str, expected: str) -> bool:
    """Compare two hex digests, ignoring case and surrounding spaces."""
    return hmac.compare_digest(
        actual.strip().lower().encode(), expected.strip().lower().encode(),
    )
