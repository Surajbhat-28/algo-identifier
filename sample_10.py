class MergeSorter:
    def sort(self, nums):
        if len(nums) <= 1:
            return nums
        mid = len(nums) // 2
        return self._merge(self.sort(nums[:mid]), self.sort(nums[mid:]))

    def _merge(self, a, b):
        out = []
        ia = ib = 0
        while ia < len(a) and ib < len(b):
            if a[ia] <= b[ib]:
                out.append(a[ia])
                ia += 1
            else:
                out.append(b[ib])
                ib += 1
        out.extend(a[ia:])
        out.extend(b[ib:])
        return out
