class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n-1 != len(edges):
            return False
        
        parent = [i for i in range(n)]

        def find(x):
            while x != parent[x]:
                x = parent[x]
            return x
        def union(x,y):
            x = find(x)
            y = find(y)
            if x == y:
                return False
            parent[x] = y
            return True



        for x,y in edges:
            if not union(x,y):
                return False
        return True


        