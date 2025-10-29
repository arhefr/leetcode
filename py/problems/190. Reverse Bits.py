class Solution:
    def reverseBits(self, n):
        result = 0
        for _ in range(32):
            result = (result << 1) | (n & 1)
            n >>= 1
        print(bin(result)[2:], bin(n)[2:])
        return result

s = Solution; print(s.reverseBits(s, 43261596))