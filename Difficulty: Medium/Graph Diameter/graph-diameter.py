from collections import deque

class Solution:
    def diameter(self, adj: list) -> int:
        def bfs(start):
            n = len(adj)
            dist = [-1] * n
            dist[start] = 0
            q = deque([start])
            farthest_node = start
            
            while q:
                u = q.popleft()
                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        if dist[v] > dist[farthest_node]:
                            farthest_node = v
                        q.append(v)
            
            return farthest_node, dist[farthest_node]
        
        # Step 1: Find farthest node from node 0
        u, _ = bfs(0)
        
        # Step 2: Find farthest node from u — that distance is the diameter
        _, diameter = bfs(u)
        
        return diameter