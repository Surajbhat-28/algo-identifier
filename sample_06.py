def sort_with_buf(arr):
    buf = [0] * len(arr)

    def split(l, r):
        if l >= r:
            return
        m = (l + r) // 2
        split(l, m)
        split(m + 1, r)
        for idx in range(l, r + 1):
            buf[idx] = arr[idx]
        p, q, dst = l, m + 1, l
        while p <= m and q <= r:
            if buf[p] <= buf[q]:
                arr[dst] = buf[p]
                p += 1
            else:
                arr[dst] = buf[q]
                q += 1
            dst += 1
        while p <= m:
            arr[dst] = buf[p]
            p += 1
            dst += 1

    if arr:
        split(0, len(arr) - 1)
    return arr
