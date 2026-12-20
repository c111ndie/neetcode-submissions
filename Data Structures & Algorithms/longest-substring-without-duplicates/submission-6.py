class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        substring = set()
        l, r = 0, 0
        while r < len(s):
            while s[r] in substring:
                res = max(res, r-l)
                substring.remove(s[l])
                l += 1
            substring.add(s[r])
            r += 1
        return max(res, r-l)
        
