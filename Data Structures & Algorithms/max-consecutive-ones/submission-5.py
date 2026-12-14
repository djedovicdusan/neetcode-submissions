class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        r, c = 0, 0
        for n in nums:
            c = c + 1 if n else 0
            r = max(r, c)
        return r
            