#include <vector>
#include <utility>
void bubbleSmallestLeft(std::vector<int>& seq) {
    int n = seq.size();
    for (int i = 0; i < n; ++i) {
        for (int j = n - 1; j > i; --j) {
            if (seq[j] < seq[j - 1]) {
                std::swap(seq[j], seq[j - 1]);
            }
        }
    }
}
