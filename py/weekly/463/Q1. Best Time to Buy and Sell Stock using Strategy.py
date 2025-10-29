from typing import List

class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        n = len(prices); base = []; first = last = 0

        for i in range(n):
            base.append(prices[i]*strategy[i])
            if i < n/k:
                first += prices[i]*0
                last += prices[i]*strategy[i]
            elif i >= n/k:
                first += prices[i]*strategy[i]
                last += prices[i]*1

        print(first, last, base)
print(Solution.maxProfit(Solution, prices = [4,2,8], strategy = [-1,0,1], k = 2))