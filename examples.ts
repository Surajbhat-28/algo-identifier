import type { Language } from './types';

export interface CodeExample {
  id: string;
  label: string;
  language: Language;
  code: string;
}

export const CODE_EXAMPLES: CodeExample[] = [
  {
    id: 'bubble-py',
    label: 'Bubble Sort (Py)',
    language: 'python',
    code: `def sort_list(nums):
    n = len(nums)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swapped = True
        if not swapped:
            break
    return nums`,
  },
  {
    id: 'merge-py',
    label: 'Merge Sort (Py)',
    language: 'python',
    code: `def solve(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = solve(arr[:mid])
    right = solve(arr[mid:])
    res = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res`,
  },
  {
    id: 'quick-cpp',
    label: 'Quick Sort (C++)',
    language: 'cpp',
    code: `#include <vector>
#include <utility>
using namespace std;

int split(vector<int>& v, int lo, int hi) {
    int pivot = v[hi];
    int i = lo - 1;
    for (int j = lo; j < hi; j++) {
        if (v[j] <= pivot) {
            i++;
            swap(v[i], v[j]);
        }
    }
    swap(v[i + 1], v[hi]);
    return i + 1;
}

void sortRange(vector<int>& v, int lo, int hi) {
    if (lo < hi) {
        int p = split(v, lo, hi);
        sortRange(v, lo, p - 1);
        sortRange(v, p + 1, hi);
    }
}`,
  },
  {
    id: 'binary-cpp',
    label: 'Binary Search (C++)',
    language: 'cpp',
    code: `#include <vector>

int findTarget(const std::vector<int>& nums, int target) {
    int lo = 0;
    int hi = static_cast<int>(nums.size()) - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] == target) return mid;
        if (nums[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}`,
  },
  {
    id: 'bfs-py',
    label: 'BFS (Py)',
    language: 'python',
    code: `from collections import deque

def traverse(graph, start):
    visited = {start}
    q = deque([start])
    order = []
    while q:
        node = q.popleft()
        order.append(node)
        for nxt in graph[node]:
            if nxt not in visited:
                visited.add(nxt)
                q.append(nxt)
    return order`,
  },
  {
    id: 'dfs-cpp',
    label: 'DFS (C++)',
    language: 'cpp',
    code: `#include <vector>

void explore(int u, const std::vector<std::vector<int>>& adj, std::vector<bool>& seen, std::vector<int>& out) {
    seen[u] = true;
    out.push_back(u);
    for (int v : adj[u]) {
        if (!seen[v]) {
            explore(v, adj, seen, out);
        }
    }
}`,
  },
];
