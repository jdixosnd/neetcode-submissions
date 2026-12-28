class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        ans = [0]*len(temperatures)
        for i,item in enumerate(temperatures):
            while stack and stack[-1][1] < item:
                elem = stack.pop()
                ans[elem[0]] = i-elem[0]
            stack.append((i,item))
        return ans

