class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)

        right_max = [0] * n
        right_max[-1] = 0
        for i in range(n - 2, -1, -1):
            right_max[i] = max(right_max[i + 1], height[i + 1])

        total = 0
        left_max = 0
        for i in range(1, n):
            left_max = max(height[i-1], left_max)
            total += max(0, min(left_max, right_max[i]) - height[i])
        
        return total




