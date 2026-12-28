class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        rows, cols = n, n
        board = [ ["." for col in range(cols)] for r in range(rows)]
        ans = []
        DIRECTIONS = [(-1,0),(0,-1),(-1,-1),(-1,1),(1,-1)]

        def check(board,row,col):
            for dr, dc in DIRECTIONS:
                tr = row+dr
                tc = col+dc
                while 0 <= tr < rows and 0 <= tc < cols:
                    if board[tr][tc] == 'Q':
                        return False
                    tr = tr+dr
                    tc = tc+dc
            return True

        def traverse(board,col):
            if col == n:
                ans.append(["".join(elem) for elem in board])
                return

            for row in range(rows):
                if check(board,row,col):
                    board[row][col] = 'Q'
                    traverse(board,col+1)
                    board[row][col] = '.'
        traverse(board,0)
        return ans