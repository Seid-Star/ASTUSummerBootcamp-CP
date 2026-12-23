class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last_pos = {}
        total_appeal = 0
        
        for i, char in enumerate(s):
            prev = last_pos.get(char, -1)
            total_appeal += (i - prev) * (n - i)
            last_pos[char] = i
            
        return total_appeal
