from collections import deque

def level_order(graph, start):
    q = deque([start])
    visited = {start}
    levels = []
    while q:
        size = len(q)
        layer = []
        for _ in range(size):
            curr = q.popleft()
            layer.append(curr)
            for nb in graph[curr]:
                if nb not in visited:
                    visited.add(nb)
                    q.append(nb)
        levels.append(layer)
    return levels
