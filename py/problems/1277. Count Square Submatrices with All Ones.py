from typing import List

class Solution:
    def countSquares(self, matrix: List[List[int]]) -> int:
        n, m = len(matrix), len(matrix[0]); ans = 0
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0: continue
                ans += 1

                for k in range(1, min(n-i, m-j)):
                    for rowone in [row[j:j+k+1] for row in matrix[i:i+k+1]]:
                        for one in rowone:
                            if one != 1: break
                        else: continue
                        break
                    else: ans += 1; continue
                    break
        return ans
    
class Solution:
    def countSquares(self, matrix: List[List[int]]) -> int:
        m, n = len(matrix), len(matrix[0])

        dp = [[0]*(n+1) for _ in range(m+1)]
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 1:
                    dp[i+1][j+1] = min(dp[i][j], dp[i+1][j], dp[i][j+1])+1

        return sum([sum(row) for row in dp])
    
print(Solution.countSquares(Solution, matrix =
[
  [0,1,1,1],
  [1,1,1,1],
  [0,1,1,1]
]))