from typing import List

class Solution:
    def maxBalancedShipments(self, weight: List[int]) -> int:
        cnt = 0; i = len(weight)-1
        while i > 0:
            if weight[i-1] > weight[i]:
                i -= 2; cnt += 1
            else: i -= 1 

        return cnt
    
s = Solution; weight = [2,5,1,4,3]; print(s.maxBalancedShipments(s, weight));