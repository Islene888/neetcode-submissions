class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []
        res = []
        for x,y in points:
            dis = x ** 2 + y ** 2
            heapq.heappush(max_heap,[-dis,x,y])
            if len(max_heap) > k:
                heapq.heappop(max_heap)
        while max_heap:
            dis,x,y = heapq.heappop(max_heap)
            res.append([x,y])
        return res
            


        