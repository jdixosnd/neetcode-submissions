class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        for i in range(len(prices)-1):
            j = i+1
            buy_price = prices[i]
            while j < len(prices):
                sell_price = prices[j]
                max_profit = max(max_profit,sell_price-buy_price)
                j+=1
        return max_profit