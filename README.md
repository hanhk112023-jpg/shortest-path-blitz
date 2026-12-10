# Shortest Path Blitz: Fastest Solver Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![entry rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/hanhk112023-jpg/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![entry reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/hanhk112023-jpg/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

An exact single-source shortest-path solver tuned for sparse graphs with many queries sharing few sources: one Dijkstra run per distinct source, stopped as soon as every target asked from that source is settled, with a single fast integer parse of the whole case. Zero-weight edges, parallel edges, self-loops and answers past 2**53 are all handled exactly (Python integers throughout). Verified against a Bellman-Ford brute force on 300 random graphs and against every public example in the kit.

## Run

```sh
python3 main.py
```

Written for [make.fun](https://make.fun).
