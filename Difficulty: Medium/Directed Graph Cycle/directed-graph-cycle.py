class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        n = len(adj)
        state = [0] * n  # 0=unvisited, 1=visiting, 2=visited

        def dfs(u: int) -> bool:
            state[u] = 1  # mark as being visited (gray)
            for v in adj[u]:
                if state[v] == 1:
                    # back edge found → cycle
                    return True
                if state[v] == 0 and dfs(v):
                    return True
            state[u] = 2  # mark as fully processed (black)
            return False

        for i in range(n):
            if state[i] == 0:
                if dfs(i):
                    return True
        return False