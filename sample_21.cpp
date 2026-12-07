#include <vector>
class MergeSolver {
    void mergeVec(std::vector<int>& a, int l, int m, int r) {
        std::vector<int> L(a.begin() + l, a.begin() + m + 1);
        std::vector<int> R(a.begin() + m + 1, a.begin() + r + 1);
        size_t i = 0, j = 0;
        int k = l;
        while (i < L.size() && j < R.size()) {
            a[k++] = (L[i] <= R[j]) ? L[i++] : R[j++];
        }
        while (i < L.size()) a[k++] = L[i++];
        while (j < R.size()) a[k++] = R[j++];
    }
public:
    void sort(std::vector<int>& a, int l, int r) {
        if (l < r) {
            int m = (l + r) / 2;
            sort(a, l, m);
            sort(a, m + 1, r);
            mergeVec(a, l, m, r);
        }
    }
};
