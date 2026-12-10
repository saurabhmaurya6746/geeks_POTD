from collections import deque

class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        n = len(adj)
        ans = float('inf')

        for src in range(n):
            dist = [-1] * n
            parent = [-1] * n
            dist[src] = 0
            q = deque([src])

            while q:
                u = q.popleft()
                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        parent[v] = u
                        q.append(v)
                    elif v != parent[u]:
                        # Found a cycle
                        ans = min(ans, dist[u] + dist[v] + 1)

        return ans if ans != float('inf') else -1