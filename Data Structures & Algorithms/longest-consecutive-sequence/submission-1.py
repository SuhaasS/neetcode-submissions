class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not len(nums):
            return 0

        nums = set(nums)
        nums = sorted(list(nums))

        counter = 1
        max_count = 1
        for i in range(1, len(nums)):
            if nums[i-1] + 1 == nums[i]:
                counter += 1
            else:
                max_count = max(counter, max_count)
                counter = 1
        
        return max(counter, max_count)
