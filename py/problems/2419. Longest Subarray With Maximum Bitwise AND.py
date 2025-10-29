from typing import List
from itertools import combinations

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        cnt = 0; maxn = 0; maxnums = max(nums)
        for num in nums:
            if num == maxnums:
                cnt += 1
            elif cnt != 0:
                maxn = max(maxn, cnt); cnt = 0

        if cnt != 0:
            maxn = max(maxn, cnt)
        return maxn
                

s = Solution
print(s.longestSubarray(s, [3, 3, 1, 3, 3, 3]))