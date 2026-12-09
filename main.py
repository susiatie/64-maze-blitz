#!/usr/bin/env python3
"""64-Maze Blitz: fastest exact shortest-path solver for 64 grid mazes.

Reads a batch of mazes from stdin (or from the file named by argv[1])
and writes one line per maze to stdout (or to the file named by argv[2]):
the minimum number of 4-directional steps from 'S' to 'E', or -1 if
unreachable.

Grading interface (sealed rules): read the batch from /input/<id>.in
and write answers to /output/<id>.out. Standard input is closed and
standard output is not read in grading, so a program that only
prints its answers writes none. For local runs with no /input file,
it falls back to stdin/stdout (or the argv files).

Input format: line 1 is integer T (1..64). Each maze begins with 'R C'
(2 <= R, C <= 120), followed by R lines of C characters: '.' open cell,
'#' wall, 'S' start, 'E' exit.

Algorithm: level-synchronous breadth-first search on a wall-padded grid.
The grid is built with bytes.translate (C speed) and padded with a wall
border, so neighbour lookups need no bounds checks. Visited cells are
cleared in the grid itself, so each neighbour test is a single byte read.
The search stops the moment the level containing 'E' is finished, which
is exactly the shortest-path length. Standard library only, no network,
no file writes besides the optional argv output, deterministic.
"""

import glob
import os
import sys

# Byte translation table: open cells ('.', 'S', 'E') -> 1, everything else
# (notably '#') -> 0.
_TABLE = bytes(
    1 if c in (46, 69, 83) else 0  # ord('.')=46, ord('E')=69, ord('S')=83
    for c in range(256)
)


def shortest(rows, r_count, c_count):
    """Shortest S->E path length in one maze, or -1 if unreachable."""
    width = c_count + 2
    grid = bytearray(width)  # top wall border
    start = -1
    goal = -1
    for r, row in enumerate(rows):
        grid += b"\x00" + row.translate(_TABLE) + b"\x00"
        if start < 0:
            c = row.find(b"S")
            if c >= 0:
                start = (r + 1) * width + 1 + c
        if goal < 0:
            c = row.find(b"E")
            if c >= 0:
                goal = (r + 1) * width + 1 + c
    grid += bytes(width)  # bottom wall border
    if start < 0 or goal < 0:
        return -1
    if start == goal:
        return 0

    grid[start] = 0  # mark start visited
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        ap = nxt.append
        for i in frontier:
            j = i - 1
            if grid[j]:
                grid[j] = 0
                ap(j)
            j = i + 1
            if grid[j]:
                grid[j] = 0
                ap(j)
            j = i - width
            if grid[j]:
                grid[j] = 0
                ap(j)
            j = i + width
            if grid[j]:
                grid[j] = 0
                ap(j)
        if not grid[goal]:
            return dist
        if not nxt:
            return -1
        frontier = nxt
    return -1


def solve(data):
    """Parse the whole batch and return the output text."""
    tokens = data.split()
    if not tokens:
        return ""
    t = int(tokens[0])
    pos = 1
    out = []
    for _ in range(t):
        if pos + 1 >= len(tokens):
            break
        rows_n = int(tokens[pos])
        cols_n = int(tokens[pos + 1])
        pos += 2
        rows = tokens[pos:pos + rows_n]
        pos += rows_n
        if len(rows) < rows_n:
            out.append("-1")
            continue
        out.append(str(shortest(rows, rows_n, cols_n)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], "rb") as fh:
            data = fh.read()
    else:
        in_files = sorted(glob.glob("/input/*.in"))
        if in_files:
            in_path = in_files[0]
            with open(in_path, "rb") as fh:
                data = fh.read()
            result = solve(data)
            os.makedirs("/output", exist_ok=True)
            stem = os.path.splitext(os.path.basename(in_path))[0]
            with open("/output/%s.out" % stem, "w") as fh:
                fh.write(result)
            return
        data = sys.stdin.buffer.read()
    result = solve(data)
    if len(sys.argv) > 2:
        with open(sys.argv[2], "w") as fh:
            fh.write(result)
    else:
        sys.stdout.write(result)


if __name__ == "__main__":
    main()
