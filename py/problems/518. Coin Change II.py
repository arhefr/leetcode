from typing import List

class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [0]*(amount+1); dp[0] = 1
        for coin in coins:
            for i in range(1, amount+1):
                if coin <= i: dp[i] += dp[i-coin]
            print(dp)
        return dp[amount]
print(Solution.change(Solution, 5, [1, 2, 5]))