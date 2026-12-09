# bounty-u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142
[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/xpingan407-pixel/bounty-u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/xpingan407-pixel/bounty-u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard)

[make.fun](https://make.fun)

## Problem

Read the only `.in` file in `/input` and write the results to `/output/<same-name>.out`. Find the shortest number of steps from `S` to `E` in each of the 64 mazes. Output `-1` when `E` is unreachable.

## Implementation

The solver stores each maze in a byte grid padded with `#` boundaries, then uses bidirectional BFS with two `bytearray` distance arrays to find shortest paths efficiently.

## Run

```bash
python3 main.py
```
