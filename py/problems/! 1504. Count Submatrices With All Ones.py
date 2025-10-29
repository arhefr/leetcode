from typing import List

class Solution:
    def numSubmat(self, mat: List[List[int]]) -> int:
        n, m = len(mat[0]), len(mat); dp = [[0]*(n+1) for _ in range(m+1)]
        ans = 0

        x = [[0]*(n+1) for _ in range(m+1)]; y = [[0]*(n+1) for _ in range(m+1)]
        for i in range(m):
            for j in range(n):
                if mat[i][j] == 1: x[i+1][j+1] = 1+x[i+1][j]
                if mat[i][j] == 1: y[i+1][j+1] = 1+y[i][j+1]

        for i in range(1, m+1):
            for j in range(1, n+1):
                
                xs, ys = x[i][j], y[i][j]
                while i != -1:
                    if x[i][j] == xs and y[i][j] == ys:
                        i-=1; j-=1; xs -= 1; ys -= 1
                    else: break

        for f in x[1:]: print(f[1:])
        print()
        for f in y[1:]: print(f[1:])

        print(ans)

    
print(Solution.numSubmat(Solution, mat = 
                        [
                             [0,1,1,1],
                             [1,1,1,1],
                             [1,1,1,1],
                        ]))