import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = []
        for i in range(len(nums) + 1):
            buckets.append(set())
        counts = {}

        for num in nums:
            counts[num] = counts.get(num, 0) + 1
            if counts[num] > 1:
                buckets[counts[num] - 1].remove(num)
            buckets[counts[num]].add(num)

        output = []
        i = len(nums)
        while k:
            for num in buckets[i]:
                output.append(num)

                k -= 1
                if not k:
                    break
            i -= 1

            if not k:
                break

        return output

"""
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) - 1

        heap = [(count, num) for num, count in counts.items()]
        heapq.heapify(heap)

        output = []
        while k:
            output.append(heapq.heappop(heap)[1])
            k -= 1
        return output
"""