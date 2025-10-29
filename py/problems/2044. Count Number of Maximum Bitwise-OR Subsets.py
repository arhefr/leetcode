from typing import List
from itertools import combinations

class Solution:
    def countMaxOrSubsets(self, nums: List[int]) -> int:
        def bitwiseOrArr(arr: List[int]) -> int:
            bitwiseOr = 0
            for num in arr:
                bitwiseOr |= num;
            return bitwiseOr
        
        return sum([bitwiseOrArr(nums) == bitwiseOrArr(x) for k in range(1, len(nums)+1) for x in combinations(nums, r = k)])
               
        

s = Solution; nums = [3,2,1,5]
print(s.countMaxOrSubsets(s, nums))