from typing import List
from collections import defaultdict

class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        cnts = defaultdict(int); ans = maxcnt = 0
        
        for num in nums:
            cnts[num] += 1
            if cnts[num] == maxcnt: ans += cnts[num]
            elif cnts[num] > maxcnt:
                ans = maxcnt = cnts[num]
        
        return ans