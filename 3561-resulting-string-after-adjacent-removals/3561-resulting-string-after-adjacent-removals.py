class Solution:
    def resultingString(self, s: str) -> str:
        arr = []

        for c in s:
            if arr:
                a = ord(arr[-1]) - ord('a')
                b = ord(c) - ord('a')

                if abs(a - b) == 1 or abs(a - b) == 25:
                    arr.pop()
                    continue

            arr.append(c)

        return ''.join(arr)