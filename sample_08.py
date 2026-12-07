def exists_sorted(nums, target):
    low = 0
    high = len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return True
        if nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return False
