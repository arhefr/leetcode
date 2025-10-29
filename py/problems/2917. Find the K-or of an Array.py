from typing import List

class Solution:
    def findKOr(self, nums: List[int], k: int) -> int:
        bit = 0
        for i in range(32):
            cnt = 0; x = (1 << i)
            for num in nums:
                if num & x: cnt += 1
                if cnt == k:
                    bit |= x; break
        return bit
    
print(Solution.findKOr(Solution, [7,12,9,8,9,15], 4))