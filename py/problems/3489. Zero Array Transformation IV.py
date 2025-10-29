from copy import deepcopy
import time
from typing import List

# mazo recursion, not work
# class Solution(object):

#     def minZeroArray(self, nums, queries):
#         def increment(arr, query, nums):
#             for a in range(query[0], query[1]+1):
#                 if nums[a] != arr[a]:
#                     arr[a] += query[2]
#             return arr
    
#         dp = [[] for _ in range(len(queries)+1)]; dp[0].append([0]*len(nums))
#         i = 0
#         for q, query in enumerate(queries):
#             for var in dp[q]:
#                 dp[q+1].append([*var])
#                 varinc = increment([*var], query, nums)
                
#                 if all([nums[i]>=varinc[i] for i in range(len(nums))]):
#                     dp[q+1].append([*varinc])
#                     if varinc == nums:
#                         return i+1
#             i+=1
#         return -1

# class Solution:
#     def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:

#         if max(nums) == 0: return 0    
#         ans = -1
        
#         for idx, num in enumerate(nums):
#             cnts = {num}
            
#             for pos, (beg, end, val) in enumerate(queries):
#                 if beg <= idx <= end:
#                     shift = {x - val for x in cnts if x >= val}
#                     cnts|= shift


#                 if 0 in cnts:
#                     ans = max(ans, pos+1)
#                     break
            
#             if 0 not in cnts:
#                 return -1
        
#         return ans
    

class Solution:
    def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:

        if max(nums) == 0: return 0
        ans = -1

        for idx, num in enumerate(nums):
            cnts = {num}
            for pos, (beg, end, val) in enumerate(queries):
                if beg <= idx <= end:
                    cnts |= {x-val for x in cnts if x >= val}
                
                if 0 in cnts:
                    ans = max(ans, pos+1)
                    break
            
            if 0 not in cnts:
                return -1
            
        return ans


start = time.time()
s = Solution
print(s.minZeroArray(s, [1,2,3,2,6], [[0,1,1],[0,2,1],[1,4,2],[4,4,4],[3,4,1],[4,4,5]]))  # wrong answ
print(s.minZeroArray(s, [3,8], [[0,1,1],[0,1,10],[0,1,3],[1,1,6],[0,1,7],[0,0,1],[0,0,10],[1,1,5],[1,1,1]]))
print(s.minZeroArray(s, [2], [[0,0,6],[0,0,2],[0,0,9],[0,0,5],[0,0,10]]))
print(s.minZeroArray(s, [8], [[0,0,9],[0,0,9],[0,0,1],[0,0,6],[0,0,1]]))
print(time.time()-start)
