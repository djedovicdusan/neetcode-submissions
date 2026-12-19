class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        maxRight = -1
        n = len(arr)
        ans = [0] * n
        for i in range(n - 1, -1, -1):
            ans[i] = maxRight
            maxRight = max(maxRight, arr[i])

        return ans