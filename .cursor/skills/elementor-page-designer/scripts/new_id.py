#!/usr/bin/env python3
"""Generate unique Elementor element id(s).

Elementor element ids are short lowercase hex strings (7-8 chars). Use this when
authoring or copying element nodes so ids never collide within a document.

Usage:
    python3 new_id.py            # one id
    python3 new_id.py 5          # five ids
    python3 new_id.py 5 --len 8  # five 8-char ids
"""
import argparse
import secrets


def new_id(length: int = 7) -> str:
    # token_hex(4) -> 8 hex chars; slice to requested length
    return secrets.token_hex(4)[:length]


def main() -> None:
    p = argparse.ArgumentParser(description="Generate Elementor element ids")
    p.add_argument("count", nargs="?", type=int, default=1, help="how many ids")
    p.add_argument("--len", type=int, default=7, choices=(7, 8), help="id length")
    args = p.parse_args()
    seen = set()
    while len(seen) < args.count:
        seen.add(new_id(args.len))
    for i in sorted(seen):
        print(i)


if __name__ == "__main__":
    main()
