class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        for i in range(len(temperatures)):
            if stack:
                while stack and temperatures[i] > stack[-1][1]:
                    j = stack.pop()[0]
                    res[j] = i - j
            stack.append((i, temperatures[i]))
        return res