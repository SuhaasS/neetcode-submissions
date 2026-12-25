from collections import deque

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)

        d = deque()
        output = [0] * n

        for i in range(n):
            while d and temperatures[i] > d[-1][0]:
                val, index = d.pop()
                output[index] = i - index

            d.append((temperatures[i], i))

        return output
        