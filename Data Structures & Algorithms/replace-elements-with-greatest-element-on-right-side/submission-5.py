class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        mostRight = -1
        n = len(arr)
        nums = [0] * n

        for i in range(n - 1, -1, -1):
            nums[i] =  mostRight
            mostRight = max(arr[i], mostRight)

        return nums