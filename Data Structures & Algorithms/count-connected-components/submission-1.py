class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [i for i in range(n)]
        count = n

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
            if union(x,y):
                count -= 1
        return count
        