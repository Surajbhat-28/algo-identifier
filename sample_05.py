def msort(data):
    def combine(a, b):
        out = []
        p = q = 0
        while p < len(a) and q < len(b):
            if a[p] <= b[q]:
                out.append(a[p])
                p += 1
            else:
                out.append(b[q])
                q += 1
        return out + a[p:] + b[q:]

    if len(data) < 2:
        return data
    half = len(data) // 2
    return combine(msort(data[:half]), msort(data[half:]))
