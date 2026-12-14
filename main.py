"""Word Ladder Blitz: fewest one-letter substitutions, exact and fast.

Reads a batch of cases from /input/<id>.in (MAKEFUN_INPUT_DIR /
MAKEFUN_OUTPUT_DIR honoured; stdin/stdout when there is no input file)
and writes one answer per case to /output/<id>.out.

Method: bidirectional breadth-first search, one whole level at a time,
always expanding the smaller frontier. Words are encoded as integers
(int.from_bytes), so a neighbour is one integer addition and one set
lookup: for each position, try the other 25 letters. Generating
neighbours from the frontier only means a case whose start component
is small never pays to index a 20,000-word dictionary, and meeting in
the middle halves the depth explored on dense dictionaries.

Correctness of the meeting rule: a candidate answer is recorded
whenever an expanded neighbour is already reached from the other
side. The search stops only when the two frontier depths sum to at
least the best candidate found (any undiscovered chain would have to
cross between the frontiers, so it cannot be shorter), or when a
frontier empties (no chain: -1).
"""

import os
import sys


def solve_case(length, start, target, words):
    if start == target:
        return 0
    codes = {int.from_bytes(w) for w in words}
    start_code = int.from_bytes(start)
    target_code = int.from_bytes(target)
    shifts = [8 * (length - 1 - j) for j in range(length)]

    dist_a = {start_code: 0}
    dist_b = {target_code: 0}
    frontier_a = [start_code]
    frontier_b = [target_code]
    best = None

    while frontier_a and frontier_b:
        if len(frontier_a) <= len(frontier_b):
            frontier, own, other = frontier_a, dist_a, dist_b
            expanding_a = True
        else:
            frontier, own, other = frontier_b, dist_b, dist_a
            expanding_a = False
        depth = own[frontier[0]] + 1
        nxt = []
        append = nxt.append
        for code in frontier:
            for shift in shifts:
                orig = (code >> shift) & 255
                base = code - (orig << shift)
                for letter in range(97, 123):
                    if letter == orig:
                        continue
                    neighbour = base + (letter << shift)
                    if neighbour in codes:
                        other_depth = other.get(neighbour)
                        if other_depth is not None:
                            candidate = depth + other_depth
                            if best is None or candidate < best:
                                best = candidate
                        if neighbour not in own:
                            own[neighbour] = depth
                            append(neighbour)
        if expanding_a:
            frontier_a = nxt
        else:
            frontier_b = nxt
        if (
            best is not None
            and frontier_a
            and frontier_b
            and dist_a[frontier_a[0]] + dist_b[frontier_b[0]] + 1 >= best
        ):
            break

    return best if best is not None else -1


def solve(data):
    tokens = data.split()
    if not tokens:
        return b""
    answers = []
    pos = 1
    for _ in range(int(tokens[0])):
        length = int(tokens[pos])
        size = int(tokens[pos + 1])
        start = tokens[pos + 2]
        target = tokens[pos + 3]
        words = tokens[pos + 4 : pos + 4 + size]
        pos += 4 + size
        answers.append(str(solve_case(length, start, target, words)))
    return ("\n".join(answers) + "\n").encode()


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(input_dir):
        names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    if names:
        name = sorted(names)[0]
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as handle:
            handle.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
