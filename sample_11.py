from collections import deque

def bfs_parents(adj, root):
    parent = {root: None}
    q = deque([root])
    while q:
        node = q.popleft()
        for nxt in adj[node]:
            if nxt not in parent:
                parent[nxt] = node
                q.append(nxt)
    return parent
