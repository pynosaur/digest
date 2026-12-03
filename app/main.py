#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
from pathlib import Path

if __name__ == "__main__" and __package__ is None:
    sys.path.append(str(Path(__file__).resolve().parent.parent))
    __package__ = "app"

from app import __version__
from app.core.hasher import hash_stream, matches
from app.utils.doc_reader import format_help, read_app_doc

NAME = "digest"


def print_help() -> None:
    print(format_help(NAME))


def print_version() -> None:
    print(read_app_doc(NAME).get("version", __version__))


def _die(message: str) -> None:
    print(f"{NAME}: {message}", file=sys.stderr)
    sys.exit(2)


def _hash_source(source: str, algorithm: str) -> str:
    if source == "-":
        return hash_stream(sys.stdin.buffer, algorithm)
    with open(source, "rb") as stream:
        return hash_stream(stream, algorithm)


def main() -> int:
    args = sys.argv[1:]

    if args and args[0] in ("-h", "--help", "help"):
        print_help()
        return 0

    if args and args[0] in ("-v", "--version"):
        print_version()
        return 0

    algorithm = "sha256"
    expected = None
    sources = []
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in ("-a", "-c"):
            index += 1
            if index >= len(args):
                _die(f"{arg} requires a value")
            if arg == "-a":
                algorithm = args[index].lower().replace("-", "_")
            else:
                expected = args[index]
        elif arg.startswith("-") and arg != "-":
            _die(f"unknown option: {arg}")
        else:
            sources.append(arg)
        index += 1

    if not sources:
        if sys.stdin.isatty():
            print_help()
            return 0
        sources = ["-"]

    if expected is not None and len(sources) != 1:
        _die("-c checks exactly one file")

    status = 0
    for source in sources:
        try:
            checksum = _hash_source(source, algorithm)
        except ValueError as error:
            _die(str(error))
        except OSError as error:
            print(f"{NAME}: {source}: {error.strerror}", file=sys.stderr)
            status = 2
            continue
        if expected is None:
            print(f"{checksum}  {source}")
        elif matches(checksum, expected):
            print(f"OK  {source}")
        else:
            print(f"MISMATCH  {source}")
            print(f"  expected  {expected.strip().lower()}")
            print(f"  actual    {checksum}")
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main())
