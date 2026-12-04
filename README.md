# Password Generator

A command-line password generator. **Syeda Dua's password generator** — small tool, but it uses the right primitive: `secrets`, not `random`.

**[Project page →](https://syeda-duaa.github.io/tools/password-generator/)**

---

## Why this is not `random`

Python's `random` module is a **Mersenne Twister** — a predictable pseudorandom generator. Given enough output, its internal state can be reconstructed and future "random" values predicted. That is fine for a dice game and unacceptable for a password.

`secrets` draws from the operating system's CSPRNG (`os.urandom`), which is designed to be unpredictable.

```python
# wrong
import random
password = ''.join(random.choice(chars) for _ in range(length))

# right
import secrets
password = ''.join(secrets.choice(chars) for _ in range(length))
```

That single change is the difference between a toy and a tool.

## What it does

- **Exact length** — you ask for 24, you get 24
- **Guaranteed character classes** — at least one lowercase, uppercase, digit and symbol, rather than hoping chance provides them
- **No biased shuffling** — the final order is randomized by sorting on fresh CSPRNG bytes, so the guaranteed characters are not stuck at the front
- **Optional ambiguous-character exclusion** — drops `I l 1 O 0 o | ' " ` for passwords that get read aloud or retyped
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

## Structure

```
simple-password-generator-using-python/
├── README.md
└── simplepasswordgen.py    # CLI, generation logic, entropy report
```

## Author

[Syeda Dua Bukhari](https://github.com/syeda-duaa) — [portfolio](https://syeda-duaa.github.io) · [LinkedIn](https://www.linkedin.com/in/syeda-duaa-bukhari-783911352/)
