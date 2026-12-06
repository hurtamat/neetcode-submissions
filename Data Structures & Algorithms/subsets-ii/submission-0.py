class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        curPath = []

        def backtrack(start):
            res.append(curPath.copy())

            for i in range(start, len(nums)):

                if i > start and nums[i] == nums[i - 1]:
                    continue

                curPath.append(nums[i])
                backtrack(i + 1)
                curPath.pop()

        backtrack(0)
        return res

            