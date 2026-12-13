# maze-blitz-64-solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/mrrrph00/maze-blitz-64-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/mrrrph00/maze-blitz-64-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the make.fun bounty
[u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142):
the fastest Python solver for a batch of up to 64 grid mazes.

`main.py` reads the batch from `$MAKEFUN_INPUT_DIR/<id>.in` and writes
one line per maze to `$MAKEFUN_OUTPUT_DIR/<id>.out`: the minimum
4-directional steps from `S` to `E`, or `-1` if unreachable.

Speed comes from representation, not tricks: the input is parsed with
one bytes split, each maze is padded with a wall border so neighbour
checks need no bounds tests, visited cells are marked in place in the
bytearray grid (no separate visited set), and the breadth-first search
runs level by level with plain lists, stopping the moment `E` is
reached. Verified against the kit's public examples and the practice
batch (about 212,000 cells) well inside the time cap.

## Run it

```sh
mkdir -p /tmp/in /tmp/out
cp sample.in /tmp/in/case.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/case.out
```

Python 3.13 standard library only, no network.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
