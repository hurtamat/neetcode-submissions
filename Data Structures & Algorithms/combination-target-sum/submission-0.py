class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        curPath = []
        res = []

        def backtrack(i: int, rem: int):
            if rem == 0:
                res.append(curPath.copy())
                return

            if rem < 0 or i >= len(nums):
                return

            curPath.append(nums[i])
            backtrack(i, rem - nums[i])
            curPath.pop()

            backtrack(i + 1, rem)


        backtrack(0, target)
        return res
 
