class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not edges:
            return True
        gragh = defaultdict(list)
        for n1,n2 in edges:
            gragh[n1].append(n2)
            gragh[n2].append(n1)
        visited = set()
        def dfs(node,pre):
            if node in visited:
                return False
            visited.add(node)

            for nei in gragh[node]:
                if nei == pre:
                    continue

                if not dfs(nei,node):
                    return False
            return True
        return dfs(0,-1) and n == len(visited)
                


        