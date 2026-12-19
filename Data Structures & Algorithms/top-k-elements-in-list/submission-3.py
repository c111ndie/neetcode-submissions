from sortedcontainers import SortedDict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for n in nums:
            freq[n] += 1
        bucket = defaultdict(list)
        for n, f in freq.items():
            bucket[f].append(n)
        res = []
        for i in range(len(nums), -1, -1):
            if k == 0:
                return res 
            if i in bucket:
                res.extend(bucket[i])
                k -= len(bucket[i])
        return res

        
