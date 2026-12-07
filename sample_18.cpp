#include <vector>
#include <queue>
void f(const std::vector<std::vector<int>>& g, int s, std::vector<bool>& vis) {
    std::queue<int> q;
    q.push(s);
    vis[s] = true;
    while (!q.empty()) {
        int u = q.front(); q.pop();
        for (int v : g[u]) if (!vis[v]) { vis[v] = true; q.push(v); }
    }
}
