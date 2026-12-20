class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def calc_hrs(k):
            ttl = 0
            for p in piles:
                ttl += math.ceil(p / k)
            return ttl
        l = math.ceil(sum(piles) / h)
        r = max(piles)
        while l < r:
            m = (l + r) // 2
            if calc_hrs(m) <= h:
                r = m
            else:
                l = m + 1
        return r