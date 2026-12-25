class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)

        s = []
        output = [0] * n

        for i in range(n):
            while s and temperatures[i] > temperatures[s[-1]]:
                index = s.pop()
                output[index] = i - index

            s.append(i)

        return output
        