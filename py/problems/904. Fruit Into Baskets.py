from typing import List
from collections import defaultdict
class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        maxlen = 2; start = 0; n = len(fruits)
        counter = defaultdict(int)

        for end in range(n):
            counter[fruits[end]] += 1

            while len(counter) > 2:
                fs = fruits[start]
                counter[fs] -= 1
                if counter[fs] == 0: del counter[fs]
                start += 1
            maxlen = max(maxlen, end-start+1)
        
        return maxlen
s = Solution; fruits = [1,2,3,2,2]
print(s.totalFruit(s, fruits))