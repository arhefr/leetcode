from typing import List

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                stack = {-1}
                for k in range(i, i+3):
                    for m in range(j, j+3):
                        if board[k][m] == '.': continue

                        if int(board[k][m]) in stack: return False
                        stack |= {int(board[k][m])}

        vert = [{-1} for _ in range(9)]
        for i in range(9):

            stack = {-1}
            for j in range(9):
                if board[i][j] == '.': continue

                if int(board[i][j]) in stack: return False
                if int(board[i][j]) in vert[j]: return False
                stack |= {int(board[i][j])}
                vert[j] |= {int(board[i][j])}
        
        return True

print(Solution.isValidSudoku(Solution, [
    [".",".","4",".",".",".","6","3","."],
    [".",".",".",".",".",".",".",".","."],
    ["5",".",".",".",".",".",".","9","."],
    [".",".",".","5","6",".",".",".","."],
    ["4",".","3",".",".",".",".",".","1"],
    [".",".",".","7",".",".",".",".","."],
    [".",".",".","5",".",".",".",".","."],
    [".",".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".",".","."]]))
