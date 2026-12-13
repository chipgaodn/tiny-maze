# Thinking

The task is a shortest path on a grid, so breadth-first search gives the
exact answer: the first time the search reaches `E`, the number of layers
expanded is the fewest steps. `-1` when the frontier runs out.

The golfing trick is the grid layout. I join the rows with a `#` separator
into one string, so the grid width becomes `C+1` and a step is `±1` or
`±(C+1)`. The separators are walls, so a step off the end of a row lands on
a wall instead of wrapping to the next row, and the vertical step can never
land on the wrong row. That removes all row/column boundary tests except one
range check.

The search keeps one frontier set and one visited set. Each layer expands
every frontier cell to its four neighbours, keeping only open, unvisited
cells inside the grid. Every cell is visited once, so even the largest
allowed inputs (100×100 grids, 100 mazes) run in about a tenth of a second.

Two bugs I caught while testing: slicing a negative index wraps to the end
of the string, so the range check must come first; and `'' in '.SE'` is
true, so an empty slice must never be treated as an open cell. Both showed
up as wrong answers on the kit's practice test and on random mazes, and the
fix was verified against a plain reference BFS on 111 random mazes.
