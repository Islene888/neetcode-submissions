class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # Input: n = 5, edges = [[0,1],[0,2],[0,3],[1,4]]
        if not edges:
            return True

        gragh = defaultdict(list)
        for cur,nei in edges:
            gragh[cur].append(nei)
            gragh[nei].append(cur)
        visited = set()

        def dfs(node,pre):
            if node in visited:
                return False
            visited.add(node)
            for nex in gragh[node]:
                if nex == pre:
                    continue
                if not dfs(nex,node):
                    return False
            return True

        return dfs(0,-1) and n == len(visited)