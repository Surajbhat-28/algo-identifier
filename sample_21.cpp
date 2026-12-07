#include <vector>
#include <queue>

bool canReach(const std::vector<std::vector<int>>& adj, int src, int dst) {
    if (src == dst) return true;
    std::vector<bool> vis(adj.size(), false);
    std::queue<int> q;
    vis[src] = true;
    q.push(src);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : adj[u]) {
            if (v == dst) return true;
            if (!vis[v]) {
                vis[v] = true;
                q.push(v);
            }
        }
    }
    return false;
}
