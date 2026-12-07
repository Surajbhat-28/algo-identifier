#include <vector>
#include <algorithm>
void fastBubble(std::vector<int>& values) {
    int bound = static_cast<int>(values.size()) - 1;
    while (bound > 0) {
        int nextBound = 0;
        for (int i = 0; i < bound; ++i) {
            if (values[i] > values[i + 1]) {
                std::swap(values[i], values[i + 1]);
                nextBound = i;
            }
        }
        bound = nextBound;
    }
}
