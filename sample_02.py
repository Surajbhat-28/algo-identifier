def find_element(nums, key):
    for idx, val in enumerate(nums):
        if val == key:
            return idx
    return -1
