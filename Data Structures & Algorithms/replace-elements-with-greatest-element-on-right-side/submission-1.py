class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        maxRight = -1
        ans = [0] * n

        for i in range(n - 1, -1, -1):
            ans[i] = maxRight
            maxRight = max(arr[i], maxRight)

        return ans