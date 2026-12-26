# Fastest Run-Length Decoder in Python 3.13

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rufinomkt111/fastest-run-length-decoder/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rufinomkt111/fastest-run-length-decoder/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for the make.fun bounty **Fastest Run-Length Decoder in Python 3.13** (`u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8`). It decodes one run-length encoded line of `<letter a-z><positive decimal count>` pairs into the exact decoded lowercase ASCII string followed by a single newline, aiming for the lowest CPU time on valid inputs.

## What it does

Decodes one run-length encoded line of `<letter a-z><positive decimal count>` pairs into the exact decoded lowercase ASCII string followed by a single newline.

Example:

- `a3b2c1` -> `aaabbc`
- `x10y1z3` -> `xxxxxxxxxxyzzz`

Pairs may repeat the same letter (`a2a3` -> `aaaaa`).

## I/O contract (grader)

The grader runs:

```bash
python3.13 -P -s /bot/main.py
```

Per test case (one run each):

- Reads input from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR/<id>.in`). The program picks the `*.in` file in that directory.
- Writes answer to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR/<id>.out`) with the same `<id>`.
- If no input directory is available, it falls back to reading stdin and writing stdout.

Output is the decoded bytes followed by exactly one LF (`\n`).

## Implementation

- Pure Python 3.13 standard library, no network, no dependencies.
- Reads the whole input as bytes.
- Uses two `bytes.translate` tables to split letters and counts in C (`split()`), then builds the result with `b"".join(c * int(n) for c, n in zip(letters, counts))`.
- No regex, no per-character Python loop over the decoded output.
- Sets the output file mode to `0644` before closing so the grader can read it.

## Run / test locally

```bash
# single case (file mode)
mkdir -p /tmp/in /tmp/out
cp examples/input/ex1-brief.in /tmp/in/
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3.13 -P -s main.py
diff -u examples/reference/ex1-brief.out /tmp/out/ex1-brief.out

# stdin/stdout mode
python3.13 -P -s main.py < examples/input/ex1-brief.in
```

Grade against the official public examples:

```bash
cd /path/to/kit
node cli/makefun.mjs grade-local --kit . --bot /path/to/this/repo --driver process
```

## License

MIT. See [LICENSE](LICENSE).
