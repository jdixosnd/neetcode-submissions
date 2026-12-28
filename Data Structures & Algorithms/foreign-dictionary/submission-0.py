from collections import deque

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        char_dict = {}
        indegree = {}
        for word in words:                      # fixes 3 and 5
            for c in word:
                char_dict[c] = set()
                indegree[c] = 0

        for i in range(1, len(words)):
            word1 = words[i-1]
            word2 = words[i]
            if len(word1) > len(word2) and word1.startswith(word2):
                return ""                       # fixes 6
            for j in range(min(len(word1), len(word2))):
                if word1[j] != word2[j]:
                    if word2[j] not in char_dict[word1[j]]:   # fixes 4
                        char_dict[word1[j]].add(word2[j])     # fixes 1
                        indegree[word2[j]] += 1
                    break                       # fixes 2

        queue = deque(n for n in indegree if indegree[n] == 0)
        result = []
        while queue:
            node = queue.popleft()
            result.append(node)
            ns = char_dict[node]
            for n in ns:
                indegree[n]-=1
                if indegree[n] == 0:
                    queue.append(n)
        if len(result) != len(char_dict):
            return ""
        return "".join(result)