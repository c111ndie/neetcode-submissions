class Solution:
    def twoSum(self, nums, target):
        l, r = 0, len(nums)-1
        res = []
        while l < r:
            n = nums[l] + nums[r]
            if n < target:
                l += 1
            elif n > target:
                r -= 1
            else:
                res.append([nums[l], nums[r]])
                l += 1
                r -= 1
                while l < r and nums[l] == nums[l - 1]:
                    l += 1
                while l < r and nums[r] == nums[r + 1]:
                    r -= 1
        return res
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            add = self.twoSum(nums[i+1:], -1 * nums[i])
            for a in add:
                res.append([nums[i]] + a)
        return res
    