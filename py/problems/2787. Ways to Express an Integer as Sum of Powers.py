MOD = 10**9+7

class Solution:
    def numberOfWays(self, n: int, x: int) -> int:
        
        dp = [[0]*(n+1) for _ in range(n+1)]

        for i in range(1, n+1):
            for j in range(1, i+1):
                pass
print(Solution.numberOfWays(Solution, n = 300, x = 1))