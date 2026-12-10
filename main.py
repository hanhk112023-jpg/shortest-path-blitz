#!/usr/bin/env python3
"""Shortest Path Blitz: exact single-source shortest paths, fast.

Reads one case from the only file in /input (N M Q, then M directed
edges u v w, then Q queries s t) and writes one answer per query to
/output/<id>.out: the exact minimum total weight, or -1.

Strategy, tuned for the hidden-test shape (sparse graphs, many queries
sharing few sources, weights up to 1e12, answers past 2**53):

- Parse the whole file with one map(int, bytes.split()) pass.
- Group queries by source; one Dijkstra run per distinct source, and
  stop the run as soon as every target asked from that source has been
  settled (popped with its final distance).
- Adjacency as parallel lists of (neighbour, weight) tuples; distances
  in a plain list with a large sentinel; heapq for the frontier.
- Zero-weight edges are handled naturally by Dijkstra with a heap.
- Repeated query pairs are answered from the same distance table.
"""

import heapq
import os
import sys

INF = 1 << 62


def dijkstra(adj, source, targets):
    """Distances from source, stopping once all targets are settled."""
    dist = [INF] * len(adj)
    dist[source] = 0
    heap = [(0, source)]
    remaining = set(targets)
    remaining.discard(source)
    push = heapq.heappush
    pop = heapq.heappop
    while heap and remaining:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        remaining.discard(u)
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd, v))
    return dist


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n, m, q = nums[0], nums[1], nums[2]
    # Self-loops can never shorten a path (weights are non-negative),
    # so they are dropped while building the adjacency lists.
    adj = [[] for _ in range(n)]
    i = 3
    end = 3 + 3 * m
    while i < end:
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        if u != v:
            adj[u].append((v, w))
        i += 3
    # Group query indices and targets by source.
    by_source = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        entry = by_source.get(s)
        if entry is None:
            by_source[s] = entry = ([], set())
        entry[0].append((qi, t))
        entry[1].add(t)
    answers = ["-1"] * q
    for s, (queries, targets) in by_source.items():
        if len(targets) == 1 and s in targets:
            for qi, _t in queries:
                answers[qi] = "0"
            continue
        dist = dijkstra(adj, s, targets)
        for qi, t in queries:
            d = dist[t]
            if d != INF:
                answers[qi] = str(d)
    return "\n".join(answers) + "\n"


def main():
    in_dir = "/input"
    out_dir = "/output"
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if not names:
        # No graded input (local smoke run): read stdin if piped.
        data = sys.stdin.buffer.read() if not sys.stdin.isatty() else b""
        sys.stdout.write(solve(data) if data else "")
        return 0
    for name in names:
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        text = solve(data)
        out_path = os.path.join(out_dir, name[:-3] + ".out")
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(out_path, "w", encoding="utf-8") as fh:
                fh.write(text)
            try:
                os.chmod(out_path, 0o644)
            except OSError:
                pass
        except OSError as exc:
            print(f"warning: could not write {out_path}: {exc}",
                  file=sys.stderr)
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
