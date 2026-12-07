#include <vector>
void swapInts(int& x, int& y) {
    int t = x;
    x = y;
    y = t;
}

void process(std::vector<int>& data) {
    int n = data.size();
    for (int outer = 0; outer < n; ++outer) {
        for (int inner = 0; inner < n - outer - 1; ++inner) {
            if (data[inner] > data[inner + 1]) {
                swapInts(data[inner], data[inner + 1]);
            }
        }
    }
}
