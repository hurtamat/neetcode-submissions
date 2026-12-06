class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        curPath = []
        seen = [False] * len(nums)

        def backtrack():
            if len(curPath) == len(nums):
                res.append(curPath.copy())
                return

            for i in range(len(nums)):
                if seen[i]:
                    continue

                seen[i] = True
                curPath.append(nums[i])
                backtrack()
                curPath.pop()
                seen[i] = False
        
        backtrack()
        return res
                

        