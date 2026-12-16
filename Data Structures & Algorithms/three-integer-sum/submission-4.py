class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        output = set()
        for i in range(len(nums)):
            current = nums[i]
            l, r = i + 1, len(nums) - 1

            while l < r:
                left, right = nums[l], nums[r]
                #print(current, left, right)
                if left + right == -current:
                    output.add((current, left, right))
                    l += 1
                    r -= 1
                elif left + right < -current:
                    l += 1
                else:
                    r -= 1

        return [list(tup) for tup in output]
