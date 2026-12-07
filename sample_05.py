from collections import deque

def grid_bfs(grid, sr, sc):
    rows, cols = len(grid), len(grid[0])
    q = deque([(sr, sc)])
    seen = {(sr, sc)}
    visited_cells = []
    while q:
        r, c = q.popleft()
        visited_cells.append((r, c))
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen and grid[nr][nc] != 1:
                seen.add((nr, nc))
                q.append((nr, nc))
    return visited_cells
