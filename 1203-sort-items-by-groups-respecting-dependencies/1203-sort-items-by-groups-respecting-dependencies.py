from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        itemGraph = [[] for i in range(n)]
        groupGraph = [[] for i in range(m)]

        itemIn = [0] * n
        groupIn = [0] * m

        for i in range(n):
            for j in beforeItems[i]:
                if group[i] == group[j]:
                    itemGraph[j].append(i)
                    itemIn[i] += 1
                else:
                    groupGraph[group[j]].append(group[i])
                    groupIn[group[i]] += 1

        groupQueue = deque()

        for i in range(m):
            if groupIn[i] == 0:
                groupQueue.append(i)

        groupOrder = []

        while groupQueue:
            a = groupQueue.popleft()
            groupOrder.append(a)

            for b in groupGraph[a]:
                groupIn[b] -= 1

                if groupIn[b] == 0:
                    groupQueue.append(b)

        if len(groupOrder) != m:
            return []

        itemQueue = deque()

        for i in range(n):
            if itemIn[i] == 0:
                itemQueue.append(i)

        itemOrder = [[] for i in range(m)]
        count = 0

        while itemQueue:
            a = itemQueue.popleft()
            itemOrder[group[a]].append(a)
            count += 1

            for b in itemGraph[a]:
                itemIn[b] -= 1

                if itemIn[b] == 0:
                    itemQueue.append(b)

        if count != n:
            return []

        arr = []

        for i in groupOrder:
            arr.extend(itemOrder[i])

        return arr