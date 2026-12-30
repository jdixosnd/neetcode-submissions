from collections import defaultdict
class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = defaultdict(int)
        def combination(rem_amount,start):
            if (rem_amount,start) in dp:
                return dp[(rem_amount,start)]
            if rem_amount == 0:
                return 1
            elif rem_amount < 0:
                return 0
            total_combinations = 0
            for i in range(start,len(coins)):
                total_combinations += combination(rem_amount-coins[i],i)
            dp[(rem_amount,start)] = total_combinations
            return dp[(rem_amount,start)]
            
        return combination(amount,0)