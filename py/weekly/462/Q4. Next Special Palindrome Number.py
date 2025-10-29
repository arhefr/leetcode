from itertools import permutations, combinations
from time import time

class Solution:
    from itertools import combinations
    def specialPalindrome(self, n: int) -> int:
        if n == 0: return 1
        
        pals = []
        for odd in ' 13579':
            for k in range(1, 5):
                
                for even in combinations('2468', r=k):
                    comb = even; center = ''
                    if odd != ' ': comb = even + (odd,); center = odd

                    leaf = ''.join(sorted([x*(int(x)//2) for x in comb]))
                    pals.append([leaf, center])

            if odd != ' ':
                leaf = odd*(int(odd)//2)
                if leaf != '': pals.append([leaf, odd])

        ans = 10**20
        
        for leaf, center in sorted(pals, key=lambda pal: int(pal[0]+pal[1]+pal[0][::-1])):
            minpal = int(leaf+center+leaf[::-1])
            if ans < minpal: break

            if minpal > n: ans = min(ans, minpal)
            elif int(leaf[::-1]+center+leaf) > n:
                
                for p in sorted(set(permutations(leaf, r=len(leaf)))):
                    t = int(''.join(p)+center+''.join(p[::-1]))
                    if t > n: ans = min(ans, t); break

        return ans

start = time()
print(Solution.specialPalindrome(Solution, 4813937))
print(time()-start)