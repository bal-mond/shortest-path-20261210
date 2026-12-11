# Shortest Path Blitz — Fastest Dijkstra Solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bal-mond/shortest-path-20261210/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bal-mond/shortest-path-20261210/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [make.fun](https://make.fun) bounty **Shortest Path Blitz: Fastest Solver Wins** — answer single-source shortest-path queries on large sparse directed graphs with non-negative integer weights (up to 10^12, exact integers, answers past 2^53).

## Method

- **One Dijkstra per distinct source** (binary heap, `heapq`), with queries grouped by source and repeated `(s, t)` pairs deduplicated and cached.
- **Early stop**: each run ends as soon as all of that source's targets are settled — never explores past the last target asked.
- **CSR adjacency** (flat `to`/`wt` arrays with `head` offsets): cache-friendly, no per-edge tuple overhead, parallel edges kept.
- **Generation stamps** for `dist`/`target` arrays: no O(N) fresh lists per source, so the 291-source hidden test stays cheap.
- **Fast I/O**: whole file read once, `map(int, data.split())` parse, single joined write.
- `s == t` answers `0` without a search; unreachable targets stay `-1`. Exact Python ints throughout — never floats.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

Python 3.13, standard library only, no network.

## Verification (local, Python 3.12)

- Public examples: **4/4 byte-exact PASS** (ex1-brief, ex2-edges, ex3-single, p1-practice).
- Determinism: practice case run twice, byte-identical output.
- Timing: p1-practice ~120–153 ms wall (cap 1600 ms); synthetic max-bounds case (25,000 nodes / 60,000 edges / 50,000 queries, 3 sources) ~365–379 ms.
- Synthetic correctness vs an independent O(V²) brute-force Dijkstra: **64/64 cases PASS** (random small graphs with self-loops, parallel edges, 0 weights, unreachable nodes, `s == t`; big-weight chain with answers > 2^53; no-edges; many-sources; zero-cycle).
