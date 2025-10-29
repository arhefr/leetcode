class Solution:
    def doesAliceWin(self, s: str) -> bool:
        cnt = 0
        for chr in s:
            if chr in 'aeiou': cnt += 1
        
        if cnt == 0: return False
        elif cnt%2!=0: return True

        
        # n = len(s)
        # dp = [[0]*(n) for _ in range(n+1)]
        # for i in range(n-1, -1, -1):
        #     if s[i] in 'aeiou': dp[i][i] = 1
        #     for j in range(i+1, n):
        #         dp[i][j] = dp[i][i]+dp[i+1][j] 
        
class Solution:
    def doesAliceWin(self, s: str) -> bool:
        for vowel in 'aeiou':
            if vowel in s: return True
            return False
print(Solution.doesAliceWin(Solution, "leetcoder"))