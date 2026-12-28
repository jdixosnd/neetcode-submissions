class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class PrefixTree:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.is_end = True

class Solution:
    def __init__(self):
        self.trie = PrefixTree()

    def addWords(self, words):
        for word in words:
            self.trie.insert(word)

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        self.addWords( words)
        ROWS, COLS = len(board),len(board[0])
        res = set()
        visit = set() 
        def dfs(r, c, node, word):
            # 1. Base cases: out of bounds, already visited, or char not in Trie
            if (r < 0 or c < 0 or
                r == ROWS or c == COLS or
                (r, c) in visit or
                board[r][c] not in node.children):
                return

            # 2. Mark current cell as visited
            visit.add((r, c))

            # 3. Advance in the Trie and build the word
            node = node.children[board[r][c]]
            word += board[r][c]

            # 4. If this marks a complete word, record it (and keep going!)
            if node.is_end:
                res.add(word)

            # 5. Explore all 4 neighbors (down, up, right, left)
            dfs(r + 1, c, node, word)
            dfs(r - 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r, c - 1, node, word)
        

            # 6. Backtrack: unmark current cell so other paths can use it
            visit.remove((r, c))
        for r in range(ROWS):
            for c in range(COLS):
                dfs(r,c,self.trie.root,"")
        return list(res)