class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        freq_nums = sorted(counter.keys(),key=lambda x:counter[x],reverse=True)
        return freq_nums[:k]
        