def bottom_up_merge(arr):
    n = len(arr)
    width = 1
    temp = [0] * n
    while width < n:
        for start in range(0, n, 2 * width):
            mid = min(start + width, n)
            end = min(start + 2 * width, n)
            i, j, k = start, mid, start
            while i < mid and j < end:
                if arr[i] <= arr[j]:
                    temp[k] = arr[i]
                    i += 1
                else:
                    temp[k] = arr[j]
                    j += 1
                k += 1
            while i < mid:
                temp[k] = arr[i]
                i += 1
                k += 1
            while j < end:
                temp[k] = arr[j]
                j += 1
                k += 1
            arr[start:end] = temp[start:end]
        width *= 2
    return arr
