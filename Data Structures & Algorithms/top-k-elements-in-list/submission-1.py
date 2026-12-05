class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # freq = {}
        # for num in nums:
        #     freq[num] = freq.get(num,0) + 1
        # freq_nums = sorted(freq, key = freq.get,reverse = True)
        # return freq_nums[:k]
        counter = Counter(nums)
        counter = sorted(counter.items(),key= lambda x:x[1],reverse = True)
        res = []

        for num,freq in counter:
            if k>0:
                res.append(num)
                k -= 1
        return res
