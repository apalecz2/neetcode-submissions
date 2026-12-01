class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        n = len(edges)

        adj = [[] for _ in range(n + 1)]
        for u, v in edges:
            adj[u].append(v)
            adj[v]. append(u)
        
        visit = [False] * (n + 1)
        cycle = set()
        cycle_start = -1

        def dfs(node, par):
            nonlocal cycle_start
            if visit[node]:
                cycle_start = node
                return True
            
            visit[node] = True

            for nei in adj[node]:
                if nei == par:
                    continue
                if dfs(nei, node):
                    if cycle_start != -1:
                        cycle.add(node)
                    if node == cycle_start:
                        cycle_start = -1
                    return True
            
            return False

        dfs(1, -1)

        for u, v in reversed(edges):
            if u in cycle and v in cycle:
                return [u, v]
        
        return []