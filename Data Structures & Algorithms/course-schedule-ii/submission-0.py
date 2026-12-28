class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        courseStates = [0]*numCourses
        order = []
        for c1, c2 in prerequisites:
            graph[c1].append(c2)
        def dfs(course):
            if courseStates[course] == 1:
                return False
            if courseStates[course] == 2:
                return True
            courseStates[course] = 1
            for c in graph[course]:
                if not dfs(c):
                    return False
                
            courseStates[course] =2
            order.append(course)
            return True
        for c in range(numCourses):
            if courseStates[c] == 0 and not dfs(c):
                return []
            if len(order) == numCourses:
                return order