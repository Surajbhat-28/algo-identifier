def rec_bsearch(nums, key, lo, hi):
    if lo > hi:
        return -1
    m = (lo + hi) // 2
    if nums[m] == key:
        return m
    if nums[m] > key:
        return rec_bsearch(nums, key, lo, m - 1)
    return rec_bsearch(nums, key, m + 1, hi)
