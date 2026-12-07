def find_sorted(data, wanted):
    start = 0
    end = len(data) - 1
    while start <= end:
        center = (start + end) >> 1
        guess = data[center]
        if guess == wanted:
            return center
        if guess < wanted:
            start = center + 1
        else:
            end = center - 1
    return -1
