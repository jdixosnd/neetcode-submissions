import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_ = 1 
        max_ = max(piles)
        ans = -1
        while min_ < max_:
            mid = min_+ (max_ - min_) // 2
            timetaken = 0
            for pile in piles:
                timetaken+= math.ceil(pile / mid)
            if timetaken <= h:
                ans = mid
                max_= mid
            else:
                min_ = mid+1
        return min_