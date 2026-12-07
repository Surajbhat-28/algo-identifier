#include <vector>
#include <queue>

void pushNeighbors(const std::vector<std::vector<int>>& adj, int u, std::vector<bool>& seen, std::queue<int>& q) {
    for (int v : adj[u]) {
        if (!seen[v]) {
            seen[v] = true;
            q.push(v);
        }
    }
}

std::vector<int> runTraversal(const std::vector<std::vector<int>>& adj, int start) {
    std::vector<bool> seen(adj.size(), false);
    std::queue<int> q;
    std::vector<int> res;
    seen[start] = true;
    q.push(start);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        res.push_back(u);
        pushNeighbors(adj, u, seen, q);
    }
    return res;
}
