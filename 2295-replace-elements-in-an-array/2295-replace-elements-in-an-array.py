class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        a = {}

        for i in range(len(nums)):
            a[nums[i]] = i

        for i, j in operations:
            b = a[i]
            nums[b] = j

            a[j] = b
            del a[i]

        return nums