class Solution:
    def isEulerCircuit(self, adj):
        n = len(adj)

        # Find degrees and check connectivity
        odd_count = 0
        start_vertex = -1

        for i in range(n):
            degree = len(adj[i])
            if degree % 2 == 1:
                odd_count += 1
            if degree > 0 and start_vertex == -1:
                start_vertex = i

        # If all vertices have degree 0, it's an Eulerian circuit (trivial case)
        if start_vertex == -1:
            return 2

        # Check if all non-isolated vertices are connected
        if not self._isConnected(adj, start_vertex):
            return 0

        # Determine result based on odd degree count
        if odd_count == 0:
            return 2  # Eulerian Circuit
        elif odd_count == 2:
            return 1  # Eulerian Path
        else:
            return 0  # Neither

    def _isConnected(self, adj, start):
        """Check if all vertices with degree > 0 are connected using DFS"""
        n = len(adj)
        visited = [False] * n
        stack = [start]
        visited[start] = True

        while stack:
            vertex = stack.pop()
            for neighbor in adj[vertex]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)

        # Check if all non-isolated vertices are visited
        for i in range(n):
            if len(adj[i]) > 0 and not visited[i]:
                return False

        return True