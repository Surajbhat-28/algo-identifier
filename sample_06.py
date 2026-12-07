from collections import deque

def expand(adj, u, seen, q):
    for w in adj[u]:
        if w not in seen:
            seen.add(w)
            q.append(w)

def run_bfs(adj, s):
    seen = {s}
    q = deque([s])
    out = []
    while q:
        u = q.popleft()
        out.append(u)
        expand(adj, u, seen, q)
    return out
