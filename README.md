# makefun-word-ladder-blitz

[![make.fun · u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242](https://make.fun/badge/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242.svg)](https://make.fun/bounty/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242)
[![rank](https://make.fun/badge/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242/piratedyan-02/makefun-word-ladder-blitz/rank.svg)](https://make.fun/bounty/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242)
[![reward](https://make.fun/badge/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242/piratedyan-02/makefun-word-ladder-blitz/reward.svg)](https://make.fun/bounty/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242)

Entry for the make.fun bounty **"Word Ladder Blitz: Fastest Exact Python
Solver"** ($13 plus entry fees,
https://make.fun/bounty/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242),
by @piratedyan-02.

Each case gives a dictionary of equal-length lowercase words, a start word
and a target word; the program writes the fewest one-letter substitutions
that turn the start into the target using only dictionary words as steps,
or -1 when no chain exists. One answer per case, in order.

## Run it

The grader runs `main.py` once per test with the case in `/input/<id>.in`
and reads the answer from `/output/<id>.out`:

```sh
mkdir -p out && MAKEFUN_INPUT_DIR=examples/input MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## How it is fast

Bidirectional breadth-first search, one whole level at a time, always
expanding the smaller frontier, with words encoded as integers so a
neighbour is one addition and one set lookup. Generating neighbours from
the frontier only means a case whose start component is small never pays
to index a 20,000-word dictionary, and meeting in the middle halves the
depth explored on dense dictionaries. A candidate answer is kept whenever
an expanded neighbour is already reached from the other side, and the
search stops only when the frontier depths sum to at least the best
candidate, so the answer is exact.

Verified byte-for-byte on all 4 public examples in the kit (the practice
batch, a 2,000-step chain in 20,000 words plus an unreachable pair, takes
~0.17 s locally including Python start) and against a plain BFS reference
on 600 random small dictionaries.

## Note

This bounty charges a $1.75 entry fee per account (1st place pays about
$5.69 with the current fee share), so the entry is only worth submitting
if the fee is worth the shot.
