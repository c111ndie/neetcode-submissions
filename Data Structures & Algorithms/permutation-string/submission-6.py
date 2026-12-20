from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l, r = 0, 0
        chars = Counter(s1)
        tmp = chars.copy()
        while r < len(s2):
            if s2[r] in chars and chars[s2[r]] > 0:
                chars[s2[r]] -= 1
            elif s2[r] in chars and chars[s2[r]] == 0:
                while s2[l] != s2[r]:
                    chars[s2[l]] += 1
                    l += 1
                l += 1
            else:
                chars = tmp.copy()
                l = r + 1
            r += 1
            if all(c == 0 for c in chars.values()):
                return True
        return False 