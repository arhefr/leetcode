class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        return 3**19 % n == 0
    
print(Solution.isPowerOfThree(Solution, 27))