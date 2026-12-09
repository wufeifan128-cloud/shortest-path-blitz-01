# Shortest Path Blitz — Fastest Solver

Single-source shortest path solver for the make.fun bounty
`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6` (Python 3.13,
standard library only).

## Run

The grader runs `main.py` once per case: it reads `/input/<id>.in` and writes
`/output/<id>.out`. For local runs, pass paths explicitly:

```
python3 main.py <input.in> <output.out>
```

## Method

- Parse the whole input at once with `map(int, data.split())`.
- Build an adjacency list (directed; parallel edges and self-loops kept).
- Group queries by source; repeated `(s, t)` pairs share one answer, and
  `s == t` answers `0` immediately.
- Dijkstra with `heapq` (exact integers — no floats) once per distinct
  source, stopping as soon as all of that source's targets are settled.
- A version-stamped distance array avoids an O(N) clear per source, which
  matters on the many-sources test.
- No-edge inputs (`M == 0`) skip Dijkstra entirely.
- Output is one exact integer per query, in input order, `-1` if unreachable.
