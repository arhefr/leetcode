from time import time

class Solution:
    def soupServings(self, n: int) -> float:
        from functools import lru_cache
        if n > 4451: return 1

        @lru_cache(None)
        def counter(A, B):

            if A <= 0 and B <= 0: return 0.5
            if A <= 0:            return 1
            if B <= 0:            return 0

            return 0.25*(counter(A-4,B) + counter(A-3,B-1) + counter(A-2,B-2) + counter(A-1,B-3))

        m = (n+24)//25
        return counter(m, m)

n = 4451; start = time()
s = Solution; print(s.soupServings(s, n));
print(time()-start)