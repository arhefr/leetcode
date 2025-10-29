from typing import List
from sys import setrecursionlimit

setrecursionlimit(10000)
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        p = []
        def f(s: str, open: int, close: int):
            if open == close == 0: p.append(s); return

            if open != 0: f(s+'(', open-1, close)
            if close > open: f(s+')', open, close-1)
        
        f('(', n-1, n)
        return p
    
print(Solution.generateParenthesis(Solution, 1))