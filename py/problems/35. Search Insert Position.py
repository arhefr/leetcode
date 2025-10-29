from typing import List
from time import time


# class Solution:
#     def searchInsert(self, nums: List[int], target: int) -> int:
#         n = len(nums)
#         def f(l, r):
#             if l == r: return l

#             idx = (l+r)//2
#             if target > nums[idx]: return f(idx+1, r)
#             return f(l, idx)

#         return f(0, n)

class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l = 0; r = len(nums)
        while l != r:
            m = (l + r) // 2
            if target > nums[m]: l = m+1
            else: r = m
        return l

start = time(); nums = [1,3,5,5,7]; target = 6
s = Solution; print(s.searchInsert(s, nums, target))
print(time()-start)