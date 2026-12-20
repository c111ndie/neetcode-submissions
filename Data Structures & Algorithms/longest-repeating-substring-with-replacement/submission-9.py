from collections import Counter

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        cnt = Counter() 
        l, r = 0, 0
        res = 0
        while r < len(s):
            cnt[s[r]] += 1
            while r-l+1-max(cnt.values()) > k:
                cnt[s[l]] -= 1
                l += 1
            res = max(res, r-l+1)
            r += 1
        return res