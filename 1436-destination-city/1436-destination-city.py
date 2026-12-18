class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        graph = {}

        for i, j in paths:
            if i not in graph:
                graph[i] = []

            graph[i].append(j)

        for i, j in paths:
            if j not in graph:
                return j
