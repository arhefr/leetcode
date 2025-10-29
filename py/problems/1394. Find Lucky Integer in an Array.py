from typing import List
from collections import Counter

class Solution:
    def findLucky(self, arr: List[int]) -> int:
        arr.sort(); freq = {}
        for num in arr:
            if freq.get(num, -1) != -1:
                freq[num] += 1
            else:
                freq[num] = 1

        for key, val in reversed(list(freq.items())):
            if key == val:
                return val
        return -1
s = Solution; arr = [1,2,2,3,3,3,3]; print(s.findLucky(s, arr))