def lower_bound(seq, target):
    lo, hi = 0, len(seq)
    while lo < hi:
        mid = (lo + hi) // 2
        if seq[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    if lo < len(seq) and seq[lo] == target:
        return lo
    return -1
