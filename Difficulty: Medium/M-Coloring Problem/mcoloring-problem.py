class Solution:
    def graphColoring(self, adj, m):
        n = len(adj)
        colors = [0] * n  # 0 means uncolored, colors are 1..m

        def isSafe(vertex, color):
            for neighbor in adj[vertex]:
                if colors[neighbor] == color:
                    return False
            return True

        def solve(vertex):
            # All vertices colored successfully
            if vertex == n:
                return True

            # Try all colors from 1 to m
            for color in range(1, m + 1):
                if isSafe(vertex, color):
                    colors[vertex] = color
                    if solve(vertex + 1):
                        return True
                    colors[vertex] = 0  # backtrack

            return False

        return solve(0)