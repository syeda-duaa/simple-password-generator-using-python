#!/usr/bin/env python3
"""Generate a strong random password.

Uses `secrets`, not `random`: the `random` module is seeded predictably and is
unsuitable for anything security-related.

    python simplepasswordgen.py                    # 20 chars, interactive
    python simplepasswordgen.py --length 32
    python simplepasswordgen.py --length 24 --no-ambiguous --count 5
"""

from __future__ import annotations

import argparse
import math
import secrets
import string
import sys

# Characters that are easy to confuse when read aloud or retyped.
AMBIGUOUS = set("Il1O0o|`'\"")

DIGITS = string.digits
LOWERCASE = string.ascii_lowercase
UPPERCASE = string.ascii_uppercase
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?/"


def build_alphabet(use_symbols: bool, exclude_ambiguous: bool) -> str:
    """Assemble the pool every character is drawn from."""
    pool = LOWERCASE + UPPERCASE + DIGITS
    if use_symbols:
        pool += SYMBOLS
    if exclude_ambiguous:
        pool = "".join(c for c in pool if c not in AMBIGUOUS)
    return pool


def generate_password(
    length: int = 20,
    use_symbols: bool = True,
    exclude_ambiguous: bool = False,
) -> str:
    """Return a password of exactly `length` characters.

    Guarantees at least one lowercase, one uppercase and one digit (and one
    symbol when enabled) so the result is valid under common password policies
    instead of leaving it to chance.
    """
    if length < 4:
        raise ValueError("length must be at least 4")

    lower = "".join(c for c in LOWERCASE if not (exclude_ambiguous and c in AMBIGUOUS))
    upper = "".join(c for c in UPPERCASE if not (exclude_ambiguous and c in AMBIGUOUS))
    digits = "".join(c for c in DIGITS if not (exclude_ambiguous and c in AMBIGUOUS))
    symbols = "".join(c for c in SYMBOLS if not (exclude_ambiguous and c in AMBIGUOUS))

    required = [secrets.choice(lower), secrets.choice(upper), secrets.choice(digits)]
    if use_symbols:
        required.append(secrets.choice(symbols))

    pool = build_alphabet(use_symbols, exclude_ambiguous)
    remaining = [secrets.choice(pool) for _ in range(length - len(required))]

    chars = required + remaining
    # Shuffle without random.shuffle: sort by a fresh CSPRNG byte per element.
    chars.sort(key=lambda _: secrets.randbits(32))
    return "".join(chars)


def entropy_bits(length: int, pool_size: int) -> float:
    """log2(pool_size ** length) — the search space, assuming uniform draws."""
    if pool_size <= 0:
        return 0.0
    return length * math.log2(pool_size)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate strong random passwords.",
    )
    parser.add_argument(
        "-l", "--length", type=int, default=None,
        help="password length (default 20, or ask interactively)",
    )
    parser.add_argument(
        "-n", "--count", type=int, default=1,
        help="how many passwords to generate (default 1)",
    )
    parser.add_argument(
        "--no-symbols", action="store_true",
        help="exclude symbols, letters and digits only",
    )
    parser.add_argument(
        "--no-ambiguous", action="store_true",
        help="exclude look-alike characters (I l 1 O 0 o)",
    )
    parser.add_argument(
        "--quiet", action="store_true",
        help="print only the passwords, one per line",
    )
    args = parser.parse_args(argv)

    length = args.length
    if length is None:
        if sys.stdin.isatty():
            raw = input("Enter the desired password length [20]: ").strip()
            length = int(raw) if raw else 20
        else:
            length = 20

    if length < 4:
        print("Length must be at least 4.", file=sys.stderr)
        return 1

    pool = build_alphabet(not args.no_symbols, args.no_ambiguous)
    bits_each = entropy_bits(length, len(pool))

    for _ in range(max(1, args.count)):
        pw = generate_password(
            length=length,
            use_symbols=not args.no_symbols,
            exclude_ambiguous=args.no_ambiguous,
        )
        if args.quiet:
            print(pw)
        else:
            print(f"Generated Password: {pw}")
            print(f"  length {length} · pool {len(pool)} chars · ~{bits_each:.0f} bits of entropy")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
