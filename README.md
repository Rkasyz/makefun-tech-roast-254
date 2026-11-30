[![make.fun](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![rank](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/Rkasyz/makefun-tech-roast-254/rank.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![reward](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/Rkasyz/makefun-tech-roast-254/reward.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)

# One-Line Tech Roast

Entry for the make.fun bounty **"One-Line Tech Roast"**
(`u-hamsyh-one-line-tech-roast-9db19b54`, $2 winner-takes-all,
closes 1 Dec 2026 20:30 WIB). Free to enter.

## The entry

> I turned off notifications to focus, and my phone notified me that notifications were off.

90 characters, one line, UTF-8, no trailing newline. Original wording
written for this bounty.

The joke sets up a sensible act — silencing notifications to focus —
and snaps it somewhere the reader did not see coming: the phone defeats
its own purpose by announcing that notifications are off. The device
meant to protect your attention is the one interrupting you about it.

## How it works

`main.py` (Python 3 standard library only, no network, no input files)
validates the entry against the competition gate — UTF-8 text, 1 to 160
characters, single line, not only whitespace, no control characters, no
trailing newline — then writes it to `/output/entry.txt` with an atomic
write (temp file + `os.replace`) and verifies the written file byte for
byte.

## Run it

```sh
python3 main.py                 # writes /output/entry.txt
OUTPUT_DIR=/tmp/output-1 python3 main.py   # writes elsewhere (local check)
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
