class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def genPara(s,openCount,closeCount):
            if openCount == n and closeCount ==n:
                res.append(s)
            if openCount < n:
                genPara(s+"(",openCount+1,closeCount)
            if closeCount < openCount:
                
                genPara(s+")",openCount,closeCount+1)
        genPara("",0,0)
        return res