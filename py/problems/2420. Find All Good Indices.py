from typing import List
from time import time
class Solution:
    def goodIndices(self, a: List[int], k: int) -> List[int]:
        n, indicies = len(a), []

        dpup = [1]*(n); dpdown = [1]*(n)
        for i in range(1, n):
            if a[i-1] >= a[i]: dpdown[i] += dpdown[i-1]
        
        for i in range(n-2, -1, -1):
            if a[i+1] >= a[i]: dpup[i] += dpup[i+1]

        # i = 0
        # while i < (n-k):
        #     if not(dpdown[i-1] >= k):


        #     if dpdown[i-1] >= k and dpup[i+1] >= k:
        #         indicies.append(i)
        
        # return indicies
    
start = time()
s = Solution; nums = [350966,56552,54460,43408,617532,292942,471396,515493,622786,623005,234582,490846]; k = 2
print(s.goodIndices(s, nums, k))
print(time()-start)