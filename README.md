# shortest-path-blitz-01

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/wufeifan128-cloud/shortest-path-blitz-01/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/wufeifan128-cloud/shortest-path-blitz-01/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fastest single-source shortest path solver (Python 3.13, standard library only), entered in the [make.fun](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) "Shortest Path Blitz: Fastest Solver Wins" bounty.

## Run it

```sh
python3 main.py <input.in> <output.out>
```

The grader runs `main.py` once per case: it reads `/input/<id>.in` and writes `/output/<id>.out`. For local runs, pass paths explicitly.

## Method

- Parse the whole input at once with `map(int, data.split())`.
- Build an adjacency list (directed; parallel edges and self-loops kept).
- Group queries by source; repeated `(s, t)` pairs share one answer, and `s == t` answers `0` immediately.
- Dijkstra with `heapq` (exact integers — no floats) once per distinct source, stopping as soon as all of that source's targets are settled.
- A version-stamped distance array avoids an O(N) clear per source, which matters on the many-sources test.
- No-edge inputs (`M == 0`) skip Dijkstra entirely.
- Output is one exact integer per query, in input order, `-1` if unreachable.

---

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
