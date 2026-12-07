#include <vector>
void msort(std::vector<int>& d, int s, int e) {
    if (s >= e) return;
    int mid = (s + e) >> 1;
    msort(d, s, mid);
    msort(d, mid + 1, e);
    std::vector<int> tmp(e - s + 1);
    int p = s, q = mid + 1, r = 0;
    while (p <= mid || q <= e) {
        if (q > e || (p <= mid && d[p] <= d[q])) tmp[r++] = d[p++];
        else tmp[r++] = d[q++];
    }
    for (int i = 0; i < r; ++i) d[s + i] = tmp[i];
}
