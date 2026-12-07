class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        used = set()
        ret = False
        dirs = [(-1, 0), (0, -1), (1, 0), (0, 1)]


        def backtrack(col: int, row: int):
            nonlocal ret
            if ret:
                return

            if board[col][row] == word[len(used)]:
                used.add((col, row))

                if len(used) == len(word):
                    ret = True
                    used.remove((col, row)) 
                    return

                for cd, rd in dirs:
                    if 0 <= col + cd < len(board) and 0 <= row + rd < len(board[0]) and (col + cd, row + rd) not in used:
                        backtrack( col + cd, row + rd)
                
                used.remove((col, row))
                

        for i in range(len(board[0])):
            for j in range(len(board)):
                backtrack(j, i)

        return ret




        

        