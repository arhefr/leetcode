from typing import List
from collections import defaultdict
from time import sleep
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if sum(nums) == n: return n-1

        ukl = 0; ans = 0; zeros = []
        for ukr in range(n):
            
            if nums[ukr] == 0: zeros.append(ukr)

            if len(zeros) == 2:
                ans = max(ans, ukr-ukl-1)
                ukl = zeros[0]+1
                del zeros[0]
            
        return max(ans, ukr-ukl)
print(Solution.longestSubarray(Solution, [0,1,1,1,0,1,1,0,1]))