#include <vector>
#include <queue>

std::vector<int> matrixBfs(const std::vector<std::vector<int>>& mat, int s) {
    int n = mat.size();
    std::vector<int> vis(n, 0), order;
    std::queue<int> q;
    vis[s] = 1;
    q.push(s);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        order.push_back(u);
        for (int v = 0; v < n; ++v) {
            if (mat[u][v] && !vis[v]) {
                vis[v] = 1;
                q.push(v);
            }
        }
    }
    return order;
}
