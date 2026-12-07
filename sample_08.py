from collections import deque

def matrix_bfs(mat, start):
    n = len(mat)
    vis = [False] * n
    vis[start] = True
    q = deque([start])
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in range(n):
            if mat[u][v] and not vis[v]:
                vis[v] = True
                q.append(v)
    return order
