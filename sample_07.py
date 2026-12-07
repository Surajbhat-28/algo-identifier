from collections import deque

def has_path(graph, src, dst):
    if src == dst:
        return True
    visited = {src}
    q = deque([src])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v == dst:
                return True
            if v not in visited:
                visited.add(v)
                q.append(v)
    return False
