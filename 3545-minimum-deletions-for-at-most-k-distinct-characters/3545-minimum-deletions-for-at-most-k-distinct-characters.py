class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        a = set(s)
        b = len(a)
        if b <= k:
            return 0
        else:
            c = sorted(s.count(x) for x in a)
            return sum(c[:b - k])
