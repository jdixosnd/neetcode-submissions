from collections import defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        visiting = set()
        visited  = set()
        def dfs(course):
            if course in visited:
                return True
            if course in visiting:
                return False
            visiting.add(course)
            for c in graph[course]:
                if not dfs(c):
                    return False

            visiting.remove(course)
            visited.add(course)
            return True

        for c1 ,c2 in prerequisites:
            graph[c1].append(c2)
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True