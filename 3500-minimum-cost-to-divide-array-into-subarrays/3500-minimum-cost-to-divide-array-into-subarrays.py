
from collections import deque

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        a = [0] * (n + 1)
        b = [0] * (n + 1)

        for i in range(n):
            a[i + 1] = a[i] + nums[i]
            b[i + 1] = b[i] + cost[i]

        total = b[n]

        dp = [0] * (n + 1)

        q = deque()
        q.append((0, 0))

        for i in range(1, n + 1):

            while len(q) >= 2:
                m1, c1 = q[0]
                m2, c2 = q[1]

                if m1 * a[i] + c1 >= m2 * a[i] + c2:
                    q.popleft()
                else:
                    break

            m, c = q[0]

            dp[i] = a[i] * b[i] + m * a[i] + c

            m = -b[i]
            c = dp[i] + k * (total - b[i])

            while len(q) >= 2:
                m1, c1 = q[-2]
                m2, c2 = q[-1]

                if (c2 - c1) * (m2 - m) >= (c - c2) * (m1 - m2):
                    q.pop()
                else:
                    break

            q.append((m, c))

        return dp[n] + k * total
