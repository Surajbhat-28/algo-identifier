#include <vector>
using namespace std;

void orderElements(vector<int>& vec) {
    int limit = static_cast<int>(vec.size());
    bool dirty = true;
    while (dirty) {
        dirty = false;
        for (int idx = 1; idx < limit; ++idx) {
            if (vec[idx - 1] > vec[idx]) {
                int hold = vec[idx - 1];
                vec[idx - 1] = vec[idx];
                vec[idx] = hold;
                dirty = true;
            }
        }
        --limit;
    }
}
