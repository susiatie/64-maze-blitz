# 64-maze-blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/susiatie/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/susiatie/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast Python 3.13 exact shortest-path solver for 64 grid mazes. Built for the make.fun bounty "64-Maze Blitz: Fastest Python Solver Wins".

## Run it

```sh
python3 main.py
```

Reads a batch of mazes from stdin and writes one line per maze to stdout:
the minimum number of 4-directional steps from `S` to `E`, or `-1` if
unreachable.

Input format: line 1 is integer `T` (1..64). Each maze begins with `R C`
(2 <= R, C <= 120), followed by `R` lines of `C` characters: `.` open
cell, `#` wall, `S` start, `E` exit.

## How it is fast

Level-synchronous breadth-first search on a wall-padded grid:

- The grid is built with `bytes.translate` (C speed) and padded with a
  wall border, so neighbour lookups need no bounds checks.
- Visited cells are cleared in the grid itself, so each neighbour test is
  a single byte read.
- The search stops the moment the level containing `E` is finished, which
  is exactly the shortest-path length.

Standard library only. No network access, no file writes, no randomness —
output is deterministic.

## Sample

Input (`sample.txt`):

```text
2
4 5
S.#..
..#..
.#..E
.....
3 3
S#E
###
...
```

Expected output:

```text
8
-1
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=efk4svkz&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
