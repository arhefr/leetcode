from collections import Counter

class Solution:
    def reorderedPowerOf2(self, n: int) -> bool:
        def sortnums(x: int) -> str:
            return ''.join(sorted(str(x)))
        
        target = sortnums(n)
        for i in range(31):
            if sortnums(i << 1) == target: return True
        return False
    
print(Solution.reorderedPowerOf2(Solution, 46))