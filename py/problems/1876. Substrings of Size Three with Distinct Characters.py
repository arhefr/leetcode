from collections import defaultdict

class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        ukl = 0; memo = defaultdict(int); ans = 0
        

        for ukr, chr in enumerate(s):
            memo[chr] += 1

            if ukr - ukl == 3:
                delchr = s[ukl]

                memo[delchr] -= 1
                if memo[delchr] == 0: del memo[delchr]

                ukl += 1
            
            if len(memo) == 3: ans += 1
        
        return ans

print(Solution.countGoodSubstrings(Solution, ""))