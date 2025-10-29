from typing import List

class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        dp = [[0]*(n+1) for _ in range(m+1)]

        for str in strs:
            ones = zeros = 0
            for chr in str:
                if chr == '1': ones += 1
                else: zeros += 1
            
            for i in range(m, zeros-1, -1):
                for j in range(n, ones-1, -1):
                    dp[i][j] = max(dp[i][j], 1+dp[i-zeros][j-ones])
        
        return dp[m][n]
print(Solution.findMaxForm(Solution, strs = ["10","0001","111001","1","0"], m = 5, n = 3))