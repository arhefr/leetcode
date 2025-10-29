from typing import List
from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        exists = defaultdict(int)
        
        for idx, num in enumerate(nums, 1):
            if exists[target-num] != 0: return [exists[target-num]-1, idx-1]
            exists[num] = idx

print(Solution.twoSum(Solution, [3, 2, 4], 6))