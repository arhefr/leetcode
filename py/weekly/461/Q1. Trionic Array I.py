from typing import List

class Solution:
    def isTrionic(self, nums: List[int]) -> bool:

        p = q = n = False
        for i in range(1, len(nums)):

            if nums[i-1] < nums[i]:
                if not(p): p = True
                elif q and not(n): n = True

            elif nums[i-1] > nums[i]:
                if not(p): return False
                elif p and not(q) and not(n): q = True
                elif p and q and n: return False
            else: return False
            
        return p and q and n
s = Solution; nums = [5, 9, 2, 9]; print(s.isTrionic(s, nums ))