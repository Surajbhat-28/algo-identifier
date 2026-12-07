#include <vector>

template <typename T>
void mergeRange(std::vector<T>& vec, int lo, int mid, int hi) {
    std::vector<T> aux(hi - lo + 1);
    int i = lo, j = mid + 1, k = 0;
    while (i <= mid && j <= hi) {
        if (vec[i] <= vec[j]) aux[k++] = vec[i++];
        else aux[k++] = vec[j++];
    }
    while (i <= mid) aux[k++] = vec[i++];
    while (j <= hi) aux[k++] = vec[j++];
    for (int p = 0; p < k; ++p) vec[lo + p] = aux[p];
}

template <typename T>
void sortTemplate(std::vector<T>& vec, int lo, int hi) {
    if (lo >= hi) return;
    int mid = lo + (hi - lo) / 2;
    sortTemplate(vec, lo, mid);
    sortTemplate(vec, mid + 1, hi);
    mergeRange(vec, lo, mid, hi);
}
