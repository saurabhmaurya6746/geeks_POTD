import heapq

class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        INF = float('inf')
        ans = INF

        # Collect all edges (u, v, w) with u < v to avoid duplicates
        edges = []
        for u in range(n):
            for v, w in adj[u]:
                if u < v:
                    edges.append((u, v, w))

        for (a, b, w_ab) in edges:
            # Dijkstra from a to b, skipping the direct edge (a,b) / (b,a)
            dist = [INF] * n
            dist[a] = 0
            pq = [(0, a)]

            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                if u == b:
                    break
                for v, w in adj[u]:
                    # Skip the edge (a,b) being tested
                    if (u == a and v == b) or (u == b and v == a):
                        continue
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))

            if dist[b] != INF:
                ans = min(ans, w_ab + dist[b])

        return ans