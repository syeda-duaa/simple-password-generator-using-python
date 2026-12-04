# Password Generator

A command-line password generator. **Syeda Dua's password generator** — small tool, but it uses the right primitive: `secrets`, not `random`.

<p>
  <a href="https://syeda-duaa.github.io/tools/password-generator/"><img alt="Try it in the browser" src="https://img.shields.io/badge/try%20it-live%20in%20browser-0f766e?style=flat-square"></a>
  <img alt="Python" src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="stdlib only" src="https://img.shields.io/badge/dependencies-none-2E7D32?style=flat-square">
  <a href="https://github.com/syeda-duaa/simple-password-generator-using-python/blob/main/LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-green?style=flat-square"></a>
</p>

## Why this is not `random`

Python's `random` module is a **Mersenne Twister** — a predictable pseudorandom generator. Given enough output, its internal state can be reconstructed and future "random" values predicted. That is fine for a dice game and unacceptable for a password.

```mermaid
flowchart TD
  A[length and flags] --> B[Build character pools<br/>lower, upper, digits, symbols]
  B --> C[Draw from OS CSPRNG<br/>secrets.choice]
  C --> D[Guarantee one of each class]
  D --> E[Fill remaining length minus 4]
  E --> F[Shuffle using CSPRNG bytes]
  F --> G[Exact-length password]
  G --> H[Entropy report<br/>log2 of pool size to the length]

  subgraph wrong["What most generators do"]
    direction TB
    W1[random.choice] --> W2[Mersenne Twister<br/>state is recoverable]
  end

  style C fill:#0f766e,color:#fff
  classDef bad fill:#9a3412,color:#fff
  class W2 bad
```

```python
# wrong
import random
password = ''.join(random.choice(chars) for _ in range(length))

# right
import secrets
password = ''.join(secrets.choice(chars) for _ in range(length))
```

`secrets` draws from the operating system's CSPRNG (`os.urandom`), which is designed to be unpredictable. That single change is the difference between a toy and a tool.

## What it does

- **Exact length** — you ask for 24, you get 24
- **Guaranteed character classes** — at least one lowercase, uppercase, digit and symbol, rather than hoping chance provides them
- **No biased shuffling** — the final order is randomized by sorting on fresh CSPRNG bytes, so the guaranteed characters are not stuck at the front
- **Optional ambiguous-character exclusion** — drops `I l 1 O 0 o | ' "` for passwords that get read aloud or retyped
- **Entropy report** — shows the search space in bits (`log2(pool ** length)`)

## Usage

```bash
python simplepasswordgen.py                        # interactive, default 20
python simplepasswordgen.py --length 32
python simplepasswordgen.py -l 24 --no-ambiguous
python simplepasswordgen.py -n 5 --quiet           # 5 passwords, bare output
python simplepasswordgen.py -l 16 --no-symbols
```

```
$ python simplepasswordgen.py -l 16 --no-symbols
Generated Password: Q0l1SfWcEfZhP9sb
  length 16 · pool 62 chars · ~95 bits of entropy
```

| Flag | Effect |
|---|---|
| `-l`, `--length` | Password length (default 20, minimum 4) |
| `-n`, `--count` | How many to generate (default 1) |
| `--no-symbols` | Letters and digits only |
| `--no-ambiguous` | Exclude look-alike characters |
| `--quiet` | Print only the passwords — useful in scripts |

## Entropy, briefly

Entropy measures the size of the search space, assuming every character is drawn uniformly at random from a known pool. A 16-character password from a 62-character pool is about 95 bits.

```mermaid
flowchart LR
  P[Pool size] --> E[Entropy = length x log2 pool]
  L[Length] --> E
  E --> T{Under 64 bits}
  T -->|yes| W[Length is the binding constraint]
  T -->|no| H[Handling is the binding constraint]

  style H fill:#0f766e,color:#fff
  style W fill:#9a3412,color:#fff
```

This is a ceiling, not a promise: it says nothing about whether the password ends up in a shell history, a clipboard manager, or a screenshot. Entropy is the part the generator controls.

**Rule of thumb:** past roughly 80 bits, length stops being the binding constraint and handling becomes the risk.

## Install

No dependencies — standard library only.

```bash
git clone https://github.com/syeda-duaa/simple-password-generator-using-python.git
cd simple-password-generator-using-python
python simplepasswordgen.py
```

Python 3.8+.

## Verified behaviour

2,000 generated passwords were checked for length and character-class guarantees; 2,000 more with `--no-ambiguous` were checked for absence of look-alike characters. Both passed.

## Structure

```
simple-password-generator-using-python/
├── README.md
├── LICENSE
└── simplepasswordgen.py    # CLI, generation logic, entropy report
```

## Author

[Syeda Dua Bukhari](https://github.com/syeda-duaa) — [portfolio](https://syeda-duaa.github.io) · [LinkedIn](https://www.linkedin.com/in/syeda-duaa-bukhari-783911352/)
