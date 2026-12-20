from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        t_cnt = Counter(t)
        min_len = float("inf")
        start = None
        missing = len(t)
        l, r = 0, 0
        while r < len(s):
            if s[r] in t_cnt:
                if t_cnt[s[r]] > 0:
                    missing -= 1
                t_cnt[s[r]] -= 1
            while missing == 0:
                if r-l+1 < min_len:
                    min_len = r-l+1
                    start = l
                if s[l] in t_cnt:
                    t_cnt[s[l]] += 1
                    if t_cnt[s[l]] > 0:
                        missing += 1
                    
                l += 1
            r += 1
        if start is not None:
            return s[start:start+min_len]
        else:
            return ""