#include <vector>
#include <algorithm>
using namespace std;

void iterativeMergeSort(vector<int>& a) {
    int n = a.size();
    vector<int> tmp(n);
    for (int width = 1; width < n; width *= 2) {
        for (int start = 0; start < n; start += 2 * width) {
            int mid = min(start + width, n);
            int end = min(start + 2 * width, n);
            int i = start, j = mid, k = start;
            while (i < mid && j < end) {
                if (a[i] <= a[j]) tmp[k++] = a[i++];
                else tmp[k++] = a[j++];
            }
            while (i < mid) tmp[k++] = a[i++];
            while (j < end) tmp[k++] = a[j++];
            for (int p = start; p < end; ++p) a[p] = tmp[p];
        }
    }
}
