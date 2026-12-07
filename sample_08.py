def ms(a):
    if len(a) <= 1:
        return a
    m = len(a) // 2
    l, r = ms(a[:m]), ms(a[m:])
    res = []
    i = j = 0
    while i < len(l) and j < len(r):
        if l[i] <= r[j]:
            res.append(l[i]); i += 1
        else:
            res.append(r[j]); j += 1
    return res + l[i:] + r[j:]
