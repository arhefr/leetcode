from typing import List

class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        sumnums = sum(nums)
        if sumnums % 2 != 0: return False

        sumnums //= 2
        dp = [False]*(sumnums+1); dp[0] = True
        for num in nums:
            for i in range(sumnums, 0, -1):
                if i >= num: dp[i] = dp[i] or dp[i-num]
                else: break 
        return dp[sumnums]

class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        sumnums = sum(nums)
        if sumnums % 2: return False
        sumnums//=2

        bitmask = 1
        for num in nums:
            if num <= sumnums:
                bitmask |= (bitmask << num)
        
        return (bitmask >> sumnums)&1 == 1

print(Solution.canPartition(Solution, [1,6,13,6]))