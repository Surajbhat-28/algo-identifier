def first_pos(vec, target):
    lo, hi = 0, len(vec) - 1
    ans = -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if vec[mid] == target:
            ans = mid
            hi = mid - 1
        elif vec[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return ans
