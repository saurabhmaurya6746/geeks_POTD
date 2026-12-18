import heapq

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        n = len(adj)

        def dijkstra(start):
            dist = [float('inf')] * (n + 1)
            dist[start] = 0
            pq = [(0, start)]
            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                for v, w in adj[u - 1]:
                    if d + w < dist[v]:
                        dist[v] = d + w
                        heapq.heappush(pq, (d + w, v))
            return dist

        # Shortest distances from src and from dest
        dist_src = dijkstra(src)
        dist_dest = dijkstra(dest)

        shortest = dist_src[dest]

        if shortest == float('inf'):
            return [-1]

        # Greedily build lexicographically smallest shortest path
        path = [src]
        current = src

        while current != dest:
            best_next = None
            for v, w in adj[current - 1]:
                # Check if this edge can be part of a shortest path
                if dist_src[current] + w + dist_dest[v] == shortest:
                    if best_next is None or v < best_next:
                        best_next = v
            path.append(best_next)
            current = best_next

        return path