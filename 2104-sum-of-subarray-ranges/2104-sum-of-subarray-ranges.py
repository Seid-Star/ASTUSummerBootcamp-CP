from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        total = 0
        n = len(nums)
        
        for i in range(n):
            min_val = nums[i]
            max_val = nums[i]
            for j in range(i, n):
                if nums[j] < min_val:
                    min_val = nums[j]
                if nums[j] > max_val:
                    max_val = nums[j]
                total += max_val - min_val
                
        return total
