from typing import List

class Solution:
    def sumIndicesWithKSetBits(self, nums: List[int], k: int) -> int:
        return sum([x for i, x in enumerate(nums) if i.bit_count() == k])
    
nums = [5,10,1,5,2]; k = 1; print(Solution.sumIndicesWithKSetBits(Solution, nums, k))