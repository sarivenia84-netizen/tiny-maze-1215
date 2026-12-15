[![make.fun · u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/sarivenia84-netizen/tiny-maze-1215/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/sarivenia84-netizen/tiny-maze-1215/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

# Tiny Maze Shortest Path: Fewest Python Bytes Wins

`main.py` solves every maze in `/input/` and writes the shortest-path length
for each one to `/output/` (the same filenames with `.out`, `-1` for
unreachable mazes). Breadth-first search over a flat index, the grid itself
doubling as the visited set, the queue as a plain list with a head cursor —
compressed to 462 raw bytes (490.994 on the server's compressed size model),
verified at 100/100 on the public examples plus 132 fuzz/stress mazes against
a readable reference solver.
