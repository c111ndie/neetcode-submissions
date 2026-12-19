class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_strs = [str(sorted(s)) for s in strs]
        seen = defaultdict(list)
        for sort, og in zip(sorted_strs, strs):
            seen[sort].append(og)
        return list(seen.values())