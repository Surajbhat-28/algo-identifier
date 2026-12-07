#include <vector>

void combineHalves(std::vector<int>& v, int l, int m, int r, std::vector<int>& buf) {
    int i = l, j = m + 1, k = l;
    while (i <= m && j <= r) {
        if (v[i] <= v[j]) buf[k++] = v[i++];
        else buf[k++] = v[j++];
    }
    while (i <= m) buf[k++] = v[i++];
    while (j <= r) buf[k++] = v[j++];
    for (int p = l; p <= r; ++p) v[p] = buf[p];
}

void sortHelper(std::vector<int>& v, int l, int r, std::vector<int>& buf) {
    if (l >= r) return;
    int m = (l + r) >> 1;
    sortHelper(v, l, m, buf);
    sortHelper(v, m + 1, r, buf);
    combineHalves(v, l, m, r, buf);
}
