class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        l, r = 0, n - 1
        left_max, right_max = 0, 0

        total = 0
        while l < r:
            left = height[l]
            right = height[r]

            if left < right:
                left_max = max(left_max, left)
                total += left_max - left
                l += 1
            else:
                right_max = max(right_max, right)
                total += right_max - right
                r -= 1
        return total