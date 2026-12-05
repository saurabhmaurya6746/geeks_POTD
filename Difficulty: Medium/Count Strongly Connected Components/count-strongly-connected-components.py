import sys

class Solution:
    def countSCC(self, adj):
        n = len(adj)

        # ---------- Step 1: First DFS to get finishing order ----------
        visited = [False] * n
        order = []

        # Iterative DFS to avoid recursion limit on large V (up to 1e5)
        for start in range(n):
            if visited[start]:
                continue
            stack = [(start, 0)]
            visited[start] = True
            while stack:
                node, idx = stack[-1]
                if idx < len(adj[node]):
                    nxt = adj[node][idx]
                    stack[-1] = (node, idx + 1)
                    if not visited[nxt]:
                        visited[nxt] = True
                        stack.append((nxt, 0))
                else:
                    order.append(node)
                    stack.pop()

        # ---------- Step 2: Build transpose graph ----------
        radj = [[] for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                radj[v].append(u)

        # ---------- Step 3: Second DFS on transpose in reverse finishing order ----------
        visited = [False] * n
        scc_count = 0

        for start in reversed(order):
            if visited[start]:
                continue
            scc_count += 1
            # iterative DFS
            stack = [start]
            visited[start] = True
            while stack:
                node = stack.pop()
                for nxt in radj[node]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        stack.append(nxt)

        return scc_count