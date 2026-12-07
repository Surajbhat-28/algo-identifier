#include <vector>
#include <queue>
using namespace std;

vector<vector<int>> levelBFS(const vector<vector<int>>& adj, int start) {
    vector<bool> vis(adj.size(), false);
    queue<int> q;
    vector<vector<int>> levels;
    vis[start] = true;
    q.push(start);
    while (!q.empty()) {
        int sz = q.size();
        vector<int> layer;
        for (int i = 0; i < sz; ++i) {
            int u = q.front();
            q.pop();
            layer.push_back(u);
            for (int v : adj[u]) {
                if (!vis[v]) {
                    vis[v] = true;
                    q.push(v);
                }
            }
        }
        levels.push_back(layer);
    }
    return levels;
}
