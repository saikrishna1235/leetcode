
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = {}
        for i in range(numCourses):
            graph[i] = []
        for u, v in prerequisites:
            graph[v].append(u)
        d = {i: 0 for i in range(numCourses)}
        for u in graph:
            for v in graph[u]:
                d[v] += 1
        q = []
        for i in d:
            if d[i] == 0:
                q.append(i)
        ans = []
        while q:
            data = q.pop(0)
            ans.append(data)
            for i in graph[data]:
                d[i] -= 1
                if d[i] == 0:
                    q.append(i)
        return len(ans) == numCourses