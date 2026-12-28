from collections import defaultdict,deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        def is_neighbour(a,b):
            diff_count = 0
            for i in range(len(a)):
                if a[i] != b[i]:
                    if diff_count ==0:
                        diff_count =1
                    else:
                        return False
            if diff_count == 1:
                return True
        words = [beginWord] + wordList
        graph = defaultdict(list)
        for word in words:
            for anotherword in words:
                if word != anotherword:
                    if is_neighbour(word,anotherword):
                        graph[word].append(anotherword)
        queue = deque([beginWord])
        steps = 0
        visited = set()
        while queue:
            steps+=1
            for i in range(len(queue)):
                node = queue.popleft()
                if node == endWord:
                    return steps
                neighs = graph[node]
                for n in neighs:
                    if n not in visited:
                        visited.add(n)
                        queue.append(n) 
        return 0