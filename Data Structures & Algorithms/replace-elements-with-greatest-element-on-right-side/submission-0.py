class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        nums = [0] * n
        rightMax = -1

        for i in range(n - 1, -1, -1):
            nums[i] = rightMax
            rightMax = max(arr[i], rightMax)
            
        return nums

            


            