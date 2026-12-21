"""First-to-Pass Even-Square Sum (make.fun entry).

Reads one line of space-separated integers and writes the sum of the
squares of the even ones. Odd integers are ignored; zero and negative
even integers count (their squares are non-negative).

The grader passes files, not stdin/stdout: each case arrives as
<input-dir>/<id>.in and the answer goes to <output-dir>/<id>.out,
where the directories come from MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
and fall back to /input and /output. Integers may run to 1,000 digits
(500,000 of them on one line), so exact Python integers do the work.
"""

import os
import sys

# Inputs stay within 1,000 digits and answers within about 2,006, both
# under the default conversion limit; raise it anyway so a longer line
# can never trip the guard.
sys.set_int_max_str_digits(100000)


def solve(data: bytes) -> int:
    # Parity comes from the last digit alone, so odd integers (which can
    # run to 1,000 digits) never pay for an int() conversion. ASCII '0'
    # is 48, an even byte, so an even last byte means an even digit.
    # Long even tokens are cached: repeated huge values square once.
    total = 0
    cache: dict[bytes, int] = {}
    for token in data.split():
        if token[-1] & 1:
            continue
        if len(token) > 18:
            square = cache.get(token)
            if square is None:
                value = int(token)
                square = value * value
                cache[token] = square
            total += square
        else:
            value = int(token)
            total += value * value
    return total


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in sorted(os.listdir(input_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = solve(data)
        out_name = name[:-3] + ".out"
        # Plain decimal plus one line feed, written as bytes so the
        # output is byte-identical on every run.
        with open(os.path.join(output_dir, out_name), "wb") as handle:
            handle.write(str(answer).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
