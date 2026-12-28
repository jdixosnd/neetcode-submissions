class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        can_eat = []
        def can_eat_all(b):
            t = 0
            for item in piles:
                t+=math.ceil(item/b)
            return t<=h

        def check_threshold(l , u ):
            if l > u:
                return None
            mid = l + (u - l) // 2
            is_possible = can_eat_all(mid)
            if is_possible:
                can_eat.append(mid)
                check_threshold(l , mid -1 )
            else:
                check_threshold(mid +1, u)
            return None
        check_threshold(1,max(piles))
        return min(can_eat)
