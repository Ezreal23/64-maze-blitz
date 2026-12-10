[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Ezreal23/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Ezreal23/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-maze-blitz

Fastest exact shortest-path solver for grid mazes (Python 3.13, standard library only) for the [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) bounty on make.fun. Reads a batch of mazes from `/input/<id>.in`, writes one answer per maze to `/output/<id>.out`: the fewest 4-directional steps from `S` to `E`, or -1 if unreachable.

## How it is fast

- **Bidirectional breadth-first search, layer by layer.** The search runs from `S` and from `E` at once over a flat grid padded with a one-cell wall border, so neighbour lookups never need bounds checks. On long serpentine corridors and open grids this visits roughly half the cells a one-sided BFS would.
- **Lockstep layers, smaller frontier first.** The side whose current layer is smaller expands next (ties: the smaller frontier), so the two search depths stay within one of each other; within one layer expansion the smallest meeting total is returned. That is the shortest path: subpaths of a shortest path are shortest, so the first layer in which the frontiers can meet already contains a vertex of a shortest path. (Returning on the first meeting found inside a layer would be wrong — a later neighbour in the same layer can meet the other side at a smaller distance.)
- **Cheap pocket handling.** A maze whose start or exit sits in a small walled pocket costs about the pocket plus a few layers of the open side, not the whole open side, because the pocket side's frontier dies first and the search stops as soon as one side is exhausted.
- **Flat arrays, no tuples or sets in the hot loop.** The grid is one `bytearray`, visited state one `bytearray`, distances one list; the four neighbours are unrolled inline.

## Verification

- All 3 public examples correct (ex1-brief, ex2-edges, p1-practice), byte-identical on two runs. Practice test (40 mazes, ~212,000 cells): 0.056 s wall including Python startup, against a 0.75 s cap.
- 4,000 randomized differential trials against an independent deque BFS over (row, col) pairs — open grids, dense random walls, serpentine corridors, rooms with doors, walled pockets, 2×120 and 120×2 strips, perfect mazes, up to 120×120: 0 mismatches.
- Speed on this machine: practice test 1.83× faster than a reference-style one-sided layer-by-layer BFS (0.127 s vs 0.233 s over 5 runs); a generated 256,539-cell heavy batch 1.45× faster (0.031 s vs 0.045 s).

## Run

`python3 main.py` — with `/input/<id>.in` mounted it writes `/output/<id>.out`. Standard input and output are not used.

## License

MIT — see `LICENSE`.
