from typing import List

class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums); seen = [0]*(n+1)
        for num in nums:
            seen[num] = True

        for i in range(len(seen)):
            if not(seen[i]):
                return i
s = Solution; nums = [3,0,1]
print(s.missingNumber(s, nums))