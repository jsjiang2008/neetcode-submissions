class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0
        
        currLowest = prices[0]

        for i in range(1, len(prices)):
            if prices[i] < currLowest:
                currLowest = prices[i]
            else:
                ans = max(ans, prices[i] - currLowest)

        return ans