class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        
        cur_min = prices[0]
        max_profit = 0

        for price in prices:

            if price < cur_min:
                cur_min = price

            elif price - cur_min > max_profit:
                max_profit = price - cur_min

        return max_profit