from time import sleep

class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n < 1: return False
        elif n == 1: return True
        while int(n) == n:
            if n == 2: return True
            n /= 2
        return False
s = Solution; print(s.isPowerOfTwo(s, 16))