class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        
        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
                
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
                
        ans = max(max(left), max(right))
        for i in range(n):
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)
                
        for i in range(1, n - 1):
            diff = nums[i + 1] - nums[i - 1]
            if diff % 2 == 0:
                d = diff // 2
                
                if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                    L = left[i - 1]
                else:
                    L = 1
                    
                if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                    R = right[i + 1]
                else:
                    R = 1
                    
                ans = max(ans, L + 1 + R)
                
        return ans
