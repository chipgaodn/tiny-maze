# Thinking

Shortest path on a grid, so breadth-first search: the first time the search
reaches `E`, the number of layers expanded is the fewest steps; `-1` when the
frontier runs out.

The rows are joined with a `#` separator into one string, so the grid width
is `C+1` and a step is `±1` or `±(C+1)`. Separators are walls, so a step off
the end of a row lands on a wall instead of wrapping to the next row. Only
one range check remains.

The search keeps one frontier set and one visited set; every cell is visited
once, so the largest allowed inputs run in about a tenth of a second.

Two bugs caught in testing: a negative slice index wraps to the end of the
string, so the range check must come first; and `'' in '.SE'` is true, so an
empty slice must never count as open. Verified against a plain reference BFS
on 111 random mazes plus the kit's examples.
