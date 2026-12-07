def merge_desc(vec):
    if len(vec) <= 1:
        return vec
    mid = len(vec) // 2
    left = merge_desc(vec[:mid])
    right = merge_desc(vec[mid:])
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] >= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out
