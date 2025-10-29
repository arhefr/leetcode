from typing import List

class Solution:
    def sortPermutation(self, nums: List[int]) -> int:
        sortnums = [num for idx, num in enumerate(nums) if idx != num]
        if len(sortnums) < 2: return 0
        k = 0
        for i in range(31):
            for num in sortnums:
                if 1<<i & num != 1<<i: break
            else: k |= 1<<i
        return k
print(Solution.sortPermutation(Solution, [0, 1]))

