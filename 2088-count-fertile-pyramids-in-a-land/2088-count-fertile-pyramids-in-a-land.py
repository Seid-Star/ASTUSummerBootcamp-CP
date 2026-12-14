class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        count = 0

        dp = [[0] * n for i in range(m)]

        # Normal pyramids
        for i in range(m - 1, -1, -1):
            for j in range(n):
                if grid[i][j] == 1:
                    dp[i][j] = 1

                    if i + 1 < m and j - 1 >= 0 and j + 1 < n:
                        dp[i][j] += min(
                            dp[i + 1][j - 1],
                            dp[i + 1][j],
                            dp[i + 1][j + 1]
                        )

                    count += dp[i][j] - 1

        dp = [[0] * n for i in range(m)]

        # Inverse pyramids
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    dp[i][j] = 1

                    if i - 1 >= 0 and j - 1 >= 0 and j + 1 < n:
                        dp[i][j] += min(
                            dp[i - 1][j - 1],
                            dp[i - 1][j],
                            dp[i - 1][j + 1]
                        )

                    count += dp[i][j] - 1

        return count