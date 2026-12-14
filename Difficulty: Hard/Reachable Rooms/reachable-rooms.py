class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        # Build adjacency list (1-indexed to 0-indexed)
        graph = [[] for _ in range(n)]
        for u, v in gates:
            graph[u - 1].append(v - 1)
        
        # Tarjan's algorithm for SCCs
        index = 0
        indices = [-1] * n
        lowlink = [0] * n
        on_stack = [False] * n
        stack = []
        scc_id = [-1] * n
        scc_count = 0
        scc_sizes = []
        
        def strongconnect(v):
            nonlocal index, scc_count
            indices[v] = lowlink[v] = index
            index += 1
            stack.append(v)
            on_stack[v] = True
            
            for w in graph[v]:
                if indices[w] == -1:
                    strongconnect(w)
                    lowlink[v] = min(lowlink[v], lowlink[w])
                elif on_stack[w]:
                    lowlink[v] = min(lowlink[v], indices[w])
            
            if lowlink[v] == indices[v]:
                # Found an SCC
                size = 0
                while True:
                    w = stack.pop()
                    on_stack[w] = False
                    scc_id[w] = scc_count
                    size += 1
                    if w == v:
                        break
                scc_sizes.append(size)
                scc_count += 1
        
        for v in range(n):
            if indices[v] == -1:
                strongconnect(v)
        
        # Find sink SCCs (SCCs with no outgoing edges to other SCCs)
        has_outgoing = [False] * scc_count
        for u in range(n):
            for v in graph[u]:
                if scc_id[u] != scc_id[v]:
                    has_outgoing[scc_id[u]] = True
        
        sink_sccs = [i for i in range(scc_count) if not has_outgoing[i]]
        
        # If exactly one sink SCC, all its vertices are reachable from everywhere
        if len(sink_sccs) == 1:
            return scc_sizes[sink_sccs[0]]
        return 0