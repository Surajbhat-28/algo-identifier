#include <vector>
void doBubble(std::vector<int>& list) {
    int n = list.size();
    if (n < 2) return;
    bool swapped;
    do {
        swapped = false;
        for (int i = 1; i < n; ++i) {
            if (list[i - 1] > list[i]) {
                int c = list[i - 1];
                list[i - 1] = list[i];
                list[i] = c;
                swapped = true;
            }
        }
        --n;
    } while (swapped);
}
