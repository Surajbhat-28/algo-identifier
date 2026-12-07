#include <vector>
#include <queue>

std::vector<int> multiSourceBfs(int n, const std::vector<std::vector<int>>& adj, const std::vector<int>& sources) {
    std::vector<int> dist(n, -1);
    std::queue<int> q;
    for (int s : sources) {
        dist[s] = 0;
        q.push(s);
    }
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : adj[u]) {
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;
                q.push(v);
            }
        }
    }
    return dist;
}
