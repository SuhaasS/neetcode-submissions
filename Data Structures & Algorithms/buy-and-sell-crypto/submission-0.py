class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        smallest = prices[0]
        gain = 0

        for i in range(len(prices)):
            smallest = min(smallest, prices[i])
            gain = max(gain, prices[i] - smallest)
        
        return gain

        """
        n = len(prices)
        dp = [0] * n

        for i in range(1, n):
            dp[i] = max(dp[i - 1], dp[i - 1] + prices[i] - prices[i - 1])

        print(dp)

        return max(dp)"""