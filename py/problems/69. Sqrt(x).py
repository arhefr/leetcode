# class Solution:
#     def mySqrt(self, x: int) -> int:
#         if x <= 1: return x // 1

#         l = 1; r = x-1
#         while l != r: 
#             m = (l + r) // 2; sqrtpow = m*m
#             if sqrtpow < x: l = m+1
#             elif sqrtpow == x: return m
#             else: r = m

#         if l*l > x:
#             return l-1
#         return l

class Solution:
    def mySqrt(self, x: int) -> int:
        if x == 0 or x == 1: return x
        l, r = 0, x

        while l <= r:
            m = (l + r) // 2
            dif = x // m
            if dif == m: return m
            if dif > m: l = m+1
            else: r = m-1
        
        return r
    
x = 2147395599; s = Solution; print(s.mySqrt(s, x))