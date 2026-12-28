class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        for i in range(n):
            if lights[i] > 0:
                lights[i] += 1

        for i in range(n - 1, 0, -1):
            if lights[i] > 1:
                lights[i - 1] = max(lights[i - 1], lights[i] - 1)

        bulbs = 0
        i = 0
        reach = -1
        while i < n:
            if lights[i] > 0:
                reach = max(reach, i + lights[i] - 1)
            if reach >= i:
                i += 1
            else:
                bulbs += 1
                for step in (1, 2):
                    if i + step < n and lights[i + step] > 0:
                        reach = max(reach, i + step + lights[i + step] - 1)
                i += 3

        return bulbs
