class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        INF = float('inf')
        dist = [INF] * V
        dist[src] = 0

        # At most k intermediate nodes => at most k+1 edges
        for _ in range(k + 1):
            # Copy to ensure we only use results from previous iteration
            temp = dist[:]
            for u, v, w in edges:
                if dist[u] != INF and dist[u] + w < temp[v]:
                    temp[v] = dist[u] + w
            dist = temp

        return dist[dst] if dist[dst] != INF else -1