# Even-Square Sum — First to Pass

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/cholick0/even-square-sum-first-pass/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/cholick0/even-square-sum-first-pass/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty "First-to-Pass Even-Square Sum".

`main.py` (Python 3.13, standard library only) reads one line of
space-separated integers from `<input-dir>/<id>.in` and writes the sum
of the squares of the even integers to `<output-dir>/<id>.out` as one
decimal line. Odd integers are ignored; zero and negative even integers
count. Input/output directories come from `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR`, falling back to `/input` and `/output`.

Parity is read from each integer's last digit, so odd values (up to
1,000 digits) skip conversion entirely; even values use exact Python
integers, with long repeated tokens squared once and cached. A line of
500,000 integers is handled well inside the time cap.

Examples: `1 2 3 4` → `20`, `3 5 7` → `0`, `-2 0 5 10` → `104`.
