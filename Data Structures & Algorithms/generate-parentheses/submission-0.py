class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        curpath = []

        def backtrack(left: int, right: int):
            if left == 0:
                for _ in range(right):
                    curpath.append(')')
                res.append(''.join(curpath))

                for _ in range(right):
                    curpath.pop()

                return

            if right > left:
                curpath.append(')')
                backtrack(left, right - 1)
                curpath.pop()

            curpath.append('(')
            backtrack(left - 1, right)
            curpath.pop()

        backtrack(n, n)
        return res