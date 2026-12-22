class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        visited = [False] * n
        min_dist = [float('inf')] * n
        min_dist[0] = 0
        total_cost = 0
        for _ in range(n):
            u = -1
            for i in range(n):
                if not visited[i] and (
                    u == -1 or min_dist[i] < min_dist[u]
                ):
                    u = i
            visited[u] = True
            total_cost += min_dist[u]
            x1, y1 = points[u]
            for v in range(n):
                if not visited[v]:
                    x2, y2 = points[v]
                    cost = abs(x1 - x2) + abs(y1 - y2)
                    min_dist[v] = min(min_dist[v], cost)
        return total_cost