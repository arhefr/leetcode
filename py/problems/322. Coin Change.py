from typing import List

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0: return 0
        dp = [0] * (amount+1)

        for coin in coins:
            if coin > amount: continue
            dp[coin] = 1
            for i in range(coin+1, amount+1):
                if dp[i-coin] == 0: continue
                if dp[i] != 0: dp[i] = min(dp[i], 1+dp[i-coin])
                else: dp[i] = 1+dp[i-coin]
        if dp[amount] == 0: return -1
        return dp[amount]

print(Solution.coinChange(Solution, coins = [186,419,83,408], amount = 6249))