class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        cnt = 0
        n = len(nums)
        res = 0

        for i in range(n):
            cnt = cnt + 1 if nums[i] else 0

            res = max(res, cnt)

        return res
