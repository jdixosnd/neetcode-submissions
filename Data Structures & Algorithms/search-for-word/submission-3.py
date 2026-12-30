class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS,COLS = len(board),len(board[0])
        n = len(word)
        seen = set()
        DIRECTIONS = [(1,0),(0,1),(-1,0),(0,-1)]
        def isValid(r,c):
            if 0<=r<ROWS and 0<=c<COLS:
                return True
            return False
        def traverse(r,c,ind):
            
            if board[r][c] == word[ind]:
                if ind+1 == n:
                    return True
                seen.add((r,c))
                for dr,dc in DIRECTIONS:
                    ur = dr + r
                    uc = dc + c
                    if isValid(ur,uc) and (ur,uc) not in seen:
                        if traverse(ur,uc,ind+1):
                            return True
                seen.remove((r,c))
            return False
        for r in range(ROWS):
            for c in range(COLS):
                seen = set()
                if traverse(r,c,0):
                    return True
        return False
