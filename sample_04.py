def upper_bound_find(values, x):
    l, r = 0, len(values)
    while l < r:
        m = (l + r) >> 1
        if values[m] <= x:
            l = m + 1
        else:
            r = m
    if l > 0 and values[l - 1] == x:
        return l - 1
    return -1
