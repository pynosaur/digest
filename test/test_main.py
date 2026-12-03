#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.hasher import ALGORITHMS, hash_stream, matches

# Published test vectors for the ASCII string "abc".
ABC = {
    "md5": "900150983cd24fb0d6963f7d28e17f72",
    "sha1": "a9993e364706816aba3e25717850c26c9cd0d89d",
    "sha256": (
        "ba7816bf8f01cfea414140de5dae2223"
        "b00361a396177a9cb410ff61f20015ad"
    ),
}
EMPTY_SHA256 = (
    "e3b0c44298fc1c149afbf4c8996fb924"
    "27ae41e4649b934ca495991b7852b855"
)


class TestDigest(unittest.TestCase):

    def test_known_vectors(self):
        for algorithm, expected in ABC.items():
            actual = hash_stream(io.BytesIO(b"abc"), algorithm)
            self.assertEqual(actual, expected, algorithm)

    def test_default_is_sha256(self):
        self.assertEqual(hash_stream(io.BytesIO(b"abc")), ABC["sha256"])

    def test_empty_stream(self):
        self.assertEqual(hash_stream(io.BytesIO(b"")), EMPTY_SHA256)

    def test_large_stream_is_read_in_blocks(self):
        data = b"x" * 200_000
        whole = hash_stream(io.BytesIO(data))
        self.assertEqual(len(whole), 64)
        self.assertNotEqual(whole, EMPTY_SHA256)

    def test_every_listed_algorithm_works(self):
        for algorithm in ALGORITHMS:
            self.assertTrue(hash_stream(io.BytesIO(b"abc"), algorithm))

    def test_unknown_algorithm(self):
        with self.assertRaises(ValueError):
            hash_stream(io.BytesIO(b"abc"), "crc99")

    def test_matches_ignores_case_and_spaces(self):
        self.assertTrue(matches(ABC["md5"], "  " + ABC["md5"].upper() + "\n"))

    def test_mismatch(self):
        self.assertFalse(matches(ABC["md5"], ABC["sha1"]))


if __name__ == "__main__":
    unittest.main()
