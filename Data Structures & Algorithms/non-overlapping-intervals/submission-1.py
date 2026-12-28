class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: x[0])
        prevEnd = intervals[0][1]
        ans = 0
        for i in range(1,len(intervals)):
            curr = intervals[i]
            if curr[0] < prevEnd:
                #overlap
                ans+=1
                curr_min = min(curr[1],prevEnd)

                if curr_min == curr[1]:
                    prevEnd = curr[1]
            else:
                prevEnd = curr[1]
        return ans
