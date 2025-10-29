from typing import List
class Solution:
    def minTime(self, s: str, order: List[int], k: int) -> int:
        n = len(s)
        left = list(range(-1, n - 1))
        right = list(range(1, n + 1))
        print(left, right)
        cnt = n * (n + 1) // 2
        if cnt < k:
            return -1
        for t in range(n - 1, -1, -1):
            i = order[t]
            l = left[i]
            r = right[i]
            cnt -= (i - l) * (r - i)
            if cnt < k: return t
            if l >= 0: right[l] = r
            if r < n: left[r] = l
    
s = Solution; str = "abc"; order = [1,0,2]; k = 2;
print(s.minTime(s, str, order, k))