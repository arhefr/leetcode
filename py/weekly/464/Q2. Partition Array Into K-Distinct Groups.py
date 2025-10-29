from typing import List
from collections import Counter

class Solution:
    def partitionArray(self, nums: List[int], k: int) -> bool:
        n = len(nums)
        if n%k != 0: return False

        groups = n//k
        for cnt in Counter(nums).values():
            if cnt != 1 and cnt>groups: return False

        return True
print(Solution.partitionArray(Solution, nums = [43,66,66,106,33,106], k = 2))