from functools import lru_cache

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        @lru_cache(None)
        def put_aside(balance):
            if balance == 0:
                return 0
            if balance < 0:
                return float('inf')
            minCoins = float('inf')
            for coin in coins:
                minCoins = min(1 + put_aside(balance-coin), minCoins)

            return minCoins
        minCoins = put_aside(amount)
        return minCoins if minCoins != float('inf') else -1
