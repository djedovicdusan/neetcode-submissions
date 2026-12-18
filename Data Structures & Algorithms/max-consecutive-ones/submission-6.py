class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0
        res = 0

        for i in range(len(nums)):
            count = count + 1 if nums[i] else 0
            res = max(res, count)

        return res