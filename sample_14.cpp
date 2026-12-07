#include <vector>
#include <deque>

void bfsDeque(const std::vector<std::vector<int>>& adj, int root, std::vector<int>& out) {
    std::vector<bool> seen(adj.size(), false);
    std::deque<int> dq;
    seen[root] = true;
    dq.push_back(root);
    while (!dq.empty()) {
        int u = dq.front();
        dq.pop_front();
        out.push_back(u);
        for (size_t i = 0; i < adj[u].size(); ++i) {
            int v = adj[u][i];
            if (!seen[v]) {
                seen[v] = true;
                dq.push_back(v);
            }
        }
    }
}
