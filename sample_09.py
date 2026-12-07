def search_desc(scores, target):
    lo, hi = 0, len(scores) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if scores[mid] == target:
            return mid
        elif scores[mid] > target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
