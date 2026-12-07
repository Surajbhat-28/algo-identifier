def scan_list(items, wanted):
    pos = 0
    while pos < len(items):
        if items[pos] == wanted:
            return pos
        pos += 1
    return -1
