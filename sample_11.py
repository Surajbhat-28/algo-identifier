def sort_list(values):
    n = len(values)
    if n < 2:
        return list(values)
    pivot_split = n // 2
    a = sort_list(values[:pivot_split])
    b = sort_list(values[pivot_split:])
    combined = []
    i = j = 0
    while i < len(a) or j < len(b):
        if j == len(b) or (i < len(a) and a[i] <= b[j]):
            combined.append(a[i])
            i += 1
        else:
            combined.append(b[j])
            j += 1
    return combined
