class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        min_heap = []
        counter = Counter(nums)
        for num,freq in counter.items():
            heapq.heappush(min_heap,[freq,num])
            if len(min_heap) > k:
                heapq.heappop(min_heap)
        res = []
        for freq,num in min_heap:
            res.append(num)
        return res

