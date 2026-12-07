#include <unordered_map>
#include <unordered_set>
#include <vector>
#include <queue>

std::vector<int> bfsMap(const std::unordered_map<int, std::vector<int>>& graph, int start) {
    std::unordered_set<int> visited;
    std::queue<int> q;
    std::vector<int> order;
    visited.insert(start);
    q.push(start);
    while (!q.empty()) {
        int cur = q.front();
        q.pop();
        order.push_back(cur);
        auto it = graph.find(cur);
        if (it != graph.end()) {
            for (int nb : it->second) {
                if (!visited.count(nb)) {
                    visited.insert(nb);
                    q.push(nb);
                }
            }
        }
    }
    return order;
}
