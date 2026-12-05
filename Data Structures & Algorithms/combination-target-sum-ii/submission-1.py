class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        candidates.sort()
        path = []
        res = []

        def backtrack(i: int, rem: int):
            if rem == 0:
                res.append(path.copy())
                return

            if rem < 0 or len(candidates) <= i or candidates[i] > rem:
                return

            
            path.append(candidates[i])
            backtrack(i + 1, rem - candidates[i])
            path.pop()

            cur = candidates[i]

            while cur == candidates[i]:
                i+= 1
                if i >= len(candidates):
                    return

            backtrack(i, rem)

        backtrack(0, target)
        return res



        