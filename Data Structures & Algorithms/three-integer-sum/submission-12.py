class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        output = []
        for i in range(len(nums)):
            current = nums[i]
            l, r = i + 1, len(nums) - 1

            while l < r:
                left, right = nums[l], nums[r]
                if current > 0 and left > 0:
                    break
                if current < 0 and right < 0:
                    break

                if left + right == -current:
                    output.append((current, left, right))
                    l += 1
                    r -= 1
                elif left + right < -current:
                    l += 1
                else:
                    r -= 1

        return [list(tup) for tup in set(output)]
