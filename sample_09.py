from collections import deque
def g(adj, s):
    vis, q, res = {s}, deque([s]), []
    while q:
        u = q.popleft()
        res.append(u)
        for v in adj[u]:
            if v not in vis:
                vis.add(v); q.append(v)
    return res
