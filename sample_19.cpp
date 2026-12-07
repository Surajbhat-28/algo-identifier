#include <vector>
void halfOpenMerge(std::vector<int>& nums, int lo, int hi) {
    if (hi - lo <= 1) return;
    int mid = lo + (hi - lo) / 2;
    halfOpenMerge(nums, lo, mid);
    halfOpenMerge(nums, mid, hi);
    std::vector<int> merged;
    merged.reserve(hi - lo);
    int i = lo, j = mid;
    while (i < mid && j < hi) {
        if (nums[i] <= nums[j]) merged.push_back(nums[i++]);
        else merged.push_back(nums[j++]);
    }
    while (i < mid) merged.push_back(nums[i++]);
    while (j < hi) merged.push_back(nums[j++]);
    for (int idx = 0; idx < static_cast<int>(merged.size()); ++idx) {
        nums[lo + idx] = merged[idx];
    }
}
