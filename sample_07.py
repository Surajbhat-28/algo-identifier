def sort_items(items):
    if len(items) <= 1:
        return items
    mid = len(items) >> 1
    first = sort_items(items[:mid])
    second = sort_items(items[mid:])
    merged = []
    i = j = 0
    while i < len(first) and j < len(second):
        if first[i] < second[j]:
            merged.append(first[i])
            i += 1
        else:
            merged.append(second[j])
            j += 1
    return merged + first[i:] + second[j:]
