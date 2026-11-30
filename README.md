# One Word Monday

[![One Word Monday](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92.svg?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)](https://make.fun/competitions/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)
[![Rank](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/indra260/one-word-monday/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)](https://make.fun/competitions/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)
[![Reward](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/indra260/one-word-monday/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)](https://make.fun/competitions/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)

An entry for the [One Word Monday](https://make.fun/competitions/u-aldy998-one-word-monday-5ee29a92) competition on make.fun: Monday, in exactly one word.

## The entry

```
unpause
```

**7 characters** — lowercase, no trailing newline, exactly one word.

## Why this word

The weekend is a pause. Monday unpauses life: the alarm, the inbox, the
meetings all start moving again, whether we like it or not. It lands the
Monday feeling at once, and it is not the first obvious word anyone would
reach for.

## How it runs

`main.py` (Python 3.13 standard library only, no network, fully
deterministic) writes the word to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt`), validates it against the house gate
(1–16 characters, not only whitespace, exactly one word), exits non-zero if
it is out of gate, and verifies the bytes on disk afterwards.

```sh
python3 main.py
# or, as the grader does:
python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
