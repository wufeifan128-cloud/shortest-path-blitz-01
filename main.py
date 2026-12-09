# Shortest Path Blitz -- fastest solver.
#
# Reads one case from /input/<id>.in, writes answers to /output/<id>.out
# (stdin/stdout are not used by the grader). For local runs, paths may be
# given as argv[1] / argv[2], otherwise stdin/stdout are used as a fallback.
#
# Algorithm: Dijkstra (binary heap, exact integers) once per distinct query
# source. Queries are grouped by source; repeated (s, t) pairs share one
# answer. A source with few distinct targets stops as soon as they are all
# settled; a source with many targets runs a full search and answers from
# the distance array (cheaper than per-pop bookkeeping when targets cover
# the graph). Distances are reset via a touched list, so no O(N) clear per
# source, which matters on the many-sources test. Zero-weight edges,
# self-loops and parallel edges are all handled by plain Dijkstra.
# Only the standard library is used.

import os
import sys
from heapq import heappop, heappush


def find_paths():
    # Explicit argv paths win: local runs must not be hijacked by a stale
    # /input left by another job on a shared machine. The grader passes no
    # argv, so grading still uses /input/<id>.in -> /output/<id>.out.
    if len(sys.argv) >= 3:
        return sys.argv[1], sys.argv[2]
    if os.path.isdir("/input"):
        try:
            names = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
        except OSError:
            names = []
        if names:
            cid = names[0][:-3]
            os.makedirs("/output", exist_ok=True)
            return "/input/" + names[0], "/output/" + cid + ".out"
    return None, None


def main():
    in_path, out_path = find_paths()
    if in_path is None:
        data = sys.stdin.buffer.read()
    else:
        with open(in_path, "rb") as f:
            data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    ans = [-1] * q
    # by_src: source -> {target: [query indices]}
    by_src = {}
    if m == 0:
        # No edges: only s == t answers 0, the rest stay -1.
        for qi in range(q):
            if nums[idx] == nums[idx + 1]:
                ans[qi] = 0
            idx += 2
    else:
        for qi in range(q):
            s = nums[idx]
            t = nums[idx + 1]
            idx += 2
            if s == t:
                ans[qi] = 0
            else:
                d = by_src.get(s)
                if d is None:
                    by_src[s] = {t: [qi]}
                else:
                    lst = d.get(t)
                    if lst is None:
                        d[t] = [qi]
                    else:
                        lst.append(qi)

        if by_src:
            INF = 1 << 62  # larger than any possible path (< ~1e16)
            dist = [INF] * n
            tmark = [0] * n
            tcur = 0
            for s, tgt in by_src.items():
                if not adj[s]:
                    continue  # source with no outgoing edge: all -1
                dist[s] = 0
                touched = [s]
                heap = [(0, s)]
                if len(tgt) <= 64:
                    # Few distinct targets: stop once they are all settled.
                    # (Big win on the repeated-pairs test: 25 pairs, 6 sources.)
                    tcur += 1
                    for t in tgt:
                        tmark[t] = tcur
                    remaining = len(tgt)
                    while heap:
                        d, u = heappop(heap)
                        if d != dist[u]:
                            continue
                        if tmark[u] == tcur:
                            lst = tgt.pop(u, None)
                            if lst is not None:
                                for qi in lst:
                                    ans[qi] = d
                                remaining -= 1
                                if remaining == 0:
                                    break
                        for v, w in adj[u]:
                            nd = d + w
                            if nd < dist[v]:
                                if dist[v] == INF:
                                    touched.append(v)
                                dist[v] = nd
                                heappush(heap, (nd, v))
                else:
                    # Many targets: a full search, then answer from dist.
                    # Skips the per-pop target bookkeeping, which costs more
                    # than early stopping saves when targets cover the graph.
                    while heap:
                        d, u = heappop(heap)
                        if d != dist[u]:
                            continue
                        for v, w in adj[u]:
                            nd = d + w
                            if nd < dist[v]:
                                if dist[v] == INF:
                                    touched.append(v)
                                dist[v] = nd
                                heappush(heap, (nd, v))
                    for t, lst in tgt.items():
                        dt = dist[t]
                        if dt != INF:
                            for qi in lst:
                                ans[qi] = dt
                for v in touched:
                    dist[v] = INF

    out = "\n".join(map(str, ans)) + "\n"
    if out_path is None:
        sys.stdout.write(out)
    else:
        with open(out_path, "w") as f:
            f.write(out)


if __name__ == "__main__":
    main()
