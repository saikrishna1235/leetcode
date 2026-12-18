from collections import deque
class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        q = deque([0])
        visited = {0}
        while q:
            data = q.popleft()
            for i in rooms[data]:
                if i not in visited:
                    visited.add(i)
                    q.append(i)
        if len(visited) == len(rooms):
            return True
        return False
        