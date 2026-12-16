import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) - 1

        heap = [(count, num) for num, count in counts.items()]
        heapq.heapify(heap)

        output = []
        while k and heap:
            output.append(heapq.heappop(heap)[1])
            k -= 1
        return output