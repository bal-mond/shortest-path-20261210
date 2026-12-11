import os
from heapq import heappush, heappop


def main():
    names = os.listdir("/input")
    stem = names[0][:-3] if names[0].endswith(".in") else names[0]
    with open("/input/" + names[0], "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # ---- build adjacency: list of (v, w) tuples per node (input order) ----
    # Tuple-unpack iteration beats CSR index arithmetic in the hot loop:
    # measured -4% total (-10% long chain, -9% road grid) on kit + synthetic.
    adj = [[] for _ in range(n)]
    base = 3
    for i in range(m):
        j = base + 3 * i
        adj[nums[j]].append((nums[j + 1], nums[j + 2]))

    # ---- group queries by source, dedupe (s, t) pairs ----
    ans = [-1] * q
    # per source: {target: [answer indices]}
    by_src = {}
    qb = base + 3 * m
    for k in range(q):
        s = nums[qb + 2 * k]
        t = nums[qb + 2 * k + 1]
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [k]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [k]
            else:
                lst.append(k)

    # ---- per-source Dijkstra with generation stamps ----
    dist = [0] * n
    seen = [0] * n
    tmark = [0] * n
    stamp = 0
    heappush_local = heappush
    heappop_local = heappop

    for s, targets in by_src.items():
        # s == t answers are 0 without any search
        if len(targets) == 1 and s in targets:
            for k in targets[s]:
                ans[k] = 0
            continue
        stamp += 1
        if s in targets:
            for k in targets[s]:
                ans[k] = 0
            del targets[s]
        for t in targets:
            tmark[t] = stamp
        stamp_d = stamp
        seen[s] = stamp_d
        dist[s] = 0
        heap = [(0, s)]
        remaining = len(targets)
        push = heappush_local
        pop = heappop_local
        while heap and remaining:
            du, u = pop(heap)
            if seen[u] != stamp_d or du != dist[u]:
                continue
            if tmark[u] == stamp_d:
                for k in targets[u]:
                    ans[k] = du
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = du + w
                if seen[v] != stamp_d or nd < dist[v]:
                    seen[v] = stamp_d
                    dist[v] = nd
                    push(heap, (nd, v))

    out = "\n".join(map(str, ans)) + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "wb") as f:
        f.write(out.encode())


main()
