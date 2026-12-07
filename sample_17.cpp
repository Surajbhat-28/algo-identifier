#include <vector>
#include <utility>

template <typename T>
void bubble(std::vector<T>& items) {
    for (int end = static_cast<int>(items.size()) - 1; end > 0; --end) {
        bool ok = true;
        for (int p = 0; p < end; ++p) {
            if (items[p] > items[p + 1]) {
                std::swap(items[p], items[p + 1]);
                ok = false;
            }
        }
        if (ok) return;
    }
}
