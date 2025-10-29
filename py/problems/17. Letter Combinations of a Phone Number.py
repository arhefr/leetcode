from typing import List

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        n = len(digits)
        if n == 0: return []
        
        abs = {}
        i = ord('a'); cnt = 1
        while i <= ord('z'):
            cnt += 1; abs[cnt] = [chr(j) for j in range(i, i+3)]; i += 3
            if cnt == 7 or cnt == 9: abs[cnt].append(chr(i)); i += 1

        ans = []
        def f(word: str, uk: int):
            if uk == n: ans.append(word); return
            for char in abs[int(digits[uk])]: f(word+char, uk+1)

        f("", 0)

        return ans
            

print(Solution.letterCombinations(Solution, '23'))