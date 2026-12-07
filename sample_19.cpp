#include <vector>
#include <algorithm>
using namespace std;

void recBubble(vector<int>& v, int len) {
    if (len <= 1) return;
    for (int i = 0; i < len - 1; ++i) {
        if (v[i] > v[i + 1]) {
            swap(v[i], v[i + 1]);
        }
    }
    recBubble(v, len - 1);
}
