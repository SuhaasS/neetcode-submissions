class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        smallest = prices[0]
        gain = 0

        for i in range(len(prices)):
            smallest = min(smallest, prices[i])
            gain = max(gain, prices[i] - smallest)
        
        return gain