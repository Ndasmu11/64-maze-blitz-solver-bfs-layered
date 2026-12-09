# 64-maze-blitz-solver-bfs-layered

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Ndasmu11/64-maze-blitz-solver-bfs-layered/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Ndasmu11/64-maze-blitz-solver-bfs-layered/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Exact shortest-path solver for batched grid mazes, written for make.fun's
64-Maze Blitz bounty. `main.py` reads `/input/<id>.in` and writes one answer per
maze to `/output/<id>.out` (or stdin → stdout, for the listing's sample check).

Approach: each maze is laid on a flat byte grid padded with a wall border, so a
cell has four neighbours at `±1, ±w` and no bounds check. The search is a layered
breadth-first search over the frontier (a list per layer, so no per-cell distance
storage and no deque overhead); walls come from a 256-byte translate table and the
visited map is one bytearray. First hit on `E` is the minimum, unreachable → -1.

## Run it

```sh
python3 main.py < sample.txt
# grading path: a test at /input/<id>.in, answers to /output/<id>.out
python3 main.py
```

`test_main.py` checks the public sample and every practice maze against the
kit's reference answers.
