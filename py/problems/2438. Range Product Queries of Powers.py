from typing import List

MOD = 10**9+7
class Solution:
    def productQueries(self, n: int, queries: List[List[int]]) -> List[int]:
        twos = []
        for i in range(32):
            if (1 << i) & n == (1 << i): twos.append(2**i)


        ntwos = len(twos); dp = [[0]*ntwos for _ in range(ntwos)]
        for i, x in enumerate(twos):
            dp[i][i] = x
            for j in range(i+1, ntwos):
                dp[i][j] = dp[i][j-1]*twos[j]%MOD

        return [dp[l][r] for l, r in queries]

print(Solution.productQueries(Solution, n = 15, queries = [[0,1],[2,2],[0,3]]))