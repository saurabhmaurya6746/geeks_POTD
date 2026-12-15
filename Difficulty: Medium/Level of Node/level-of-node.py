from collections import deque

class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        n = len(adj)
        
        # Edge case: if x is 0, level is 0
        if x == 0:
            return 0
        
        # BFS from vertex 0
        visited = [False] * n
        queue = deque([(0, 0)])  # (vertex, level)
        visited[0] = True
        
        while queue:
            vertex, level = queue.popleft()
            
            for neighbor in adj[vertex]:
                if not visited[neighbor]:
                    if neighbor == x:
                        return level + 1
                    visited[neighbor] = True
                    queue.append((neighbor, level + 1))
        
        # x not reachable from 0
        return -1