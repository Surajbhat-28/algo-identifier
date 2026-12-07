def probe(arr, lo, hi, target):
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if arr[mid] == target:
        return mid
    if target < arr[mid]:
        return probe(arr, lo, mid - 1, target)
    return probe(arr, mid + 1, hi, target)

def search_sorted(arr, target):
    return probe(arr, 0, len(arr) - 1, target)
