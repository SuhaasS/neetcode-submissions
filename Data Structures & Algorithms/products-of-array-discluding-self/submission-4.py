
class Solution:
    # Follow-up
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        prefix = []
        product = 1
        for num in nums:
            product *= num
            prefix.append(product)

        suffix = []
        product = 1
        for i in range(n-1, -1, -1):
            product *= nums[i]
            suffix.append(product)
        
        output = [suffix[-2]]
        for i in range(1, n - 1):
            output.append(prefix[i - 1] * suffix[-2-i])
        output.append(prefix[-2])

        return output

"""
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
"""