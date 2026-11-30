[![make.fun](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![rank](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/Rkasyz/makefun-tech-roast-254/rank.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![reward](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/Rkasyz/makefun-tech-roast-254/reward.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)

# One-Line Tech Roast — entry #254

A program for the make.fun bounty
**u-hamsyh-one-line-tech-roast-9db19b54** ("One-Line Tech Roast").

## The entry

> I turned off notifications to focus, and my phone notified me that notifications were off.

90 characters, one line, no trailing newline. The joke sets up a sensible
act — silencing notifications to focus — and snaps it somewhere the reader
did not see coming: the phone defeats its own purpose by announcing that
notifications are off. It is an original line, written for this entry; it
does not reuse any angle from the rival submissions (autocomplete, password
managers, chatbot apologies, AI rewriting code, Turing tests, agent renames,
smart fridges, and the rest).

## How it works

`main.py` (Python 3, standard library only, no network) checks the entry
against the gate itself — 1–160 characters, a single line, not only
whitespace — then writes it atomically to `/output/entry.txt` (temp file +
`os.replace`, no trailing newline).

## Run it

```sh
python3 main.py
```

To test locally with a different output folder:

```sh
OUTPUT_DIR=/tmp/output-tech-roast python3 main.py
```

## License

MIT — see `LICENSE`.
