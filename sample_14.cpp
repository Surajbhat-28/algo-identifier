#include <vector>
#include <algorithm>
void f(std::vector<int>& a) {
    for (size_t i = a.size(); i > 1; --i)
        for (size_t j = 0; j + 1 < i; ++j)
            if (a[j] > a[j + 1]) std::swap(a[j], a[j + 1]);
}
