#include <vector>
void mergeDesc(std::vector<int>& v, int l, int r) {
    if (l >= r) return;
    int m = l + (r - l) / 2;
    mergeDesc(v, l, m);
    mergeDesc(v, m + 1, r);
    std::vector<int> buf;
    int i = l, j = m + 1;
    while (i <= m && j <= r) {
        if (v[i] >= v[j]) buf.push_back(v[i++]);
        else buf.push_back(v[j++]);
    }
    while (i <= m) buf.push_back(v[i++]);
    while (j <= r) buf.push_back(v[j++]);
    for (size_t k = 0; k < buf.size(); ++k) v[l + k] = buf[k];
}
