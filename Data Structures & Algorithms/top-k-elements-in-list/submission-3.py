class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # counter = Counter(nums)
        # freq_nums = sorted(counter.keys(),key=lambda x:counter[x],reverse=True)
        # return freq_nums[:k]
        freq = {}
        for num in nums:
            freq[num] = freq.get(num,0) + 1
        freq_nums = sorted(freq.items(),key=lambda x:x[1],reverse=True)
        res = []
        for num,freq in freq_nums:
            if k > 0:
                res.append(num)
                k-=1
            else:
                break
        return res




        