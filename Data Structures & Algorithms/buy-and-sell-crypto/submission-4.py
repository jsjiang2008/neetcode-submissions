class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0
        
        currLowest = prices[0]

        for price in prices:
            if price < currLowest:
                currLowest = price
            elif price - currLowest > ans:
                ans = price - currLowest

        return ans