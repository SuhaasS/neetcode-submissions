class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zero_index = None
        for i in range(len(nums)):
            num = nums[i]
            if num == 0:
                if zero_index is not None:
                    return [0] * len(nums)
                zero_index = i
            else:
                product *= num

        for i in range(len(nums)):
            if zero_index is not None and i == zero_index:
                nums[i] = product
            elif zero_index is not None:
                nums[i] = 0
            else:
                nums[i] = product // nums[i]

        return nums