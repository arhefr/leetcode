import collections, sys

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        memo = collections.defaultdict(int); size = 0
        ukl = 0; ans = [0, sys.maxsize]

        for chr in t: memo[chr] += 1

        for ukr, chr in enumerate(s): 
            if chr in memo:
                memo[chr] -= 1

                if memo[chr] == 0: size += 1
            
            while size == len(memo):
                curlen = ukr-ukl; prevlen = ans[1]-ans[0]

                if curlen < prevlen:
                    ans[0] = ukl; ans[1] = ukr
                
                leftchr = s[ukl]
                if leftchr in memo:
                    if memo[leftchr] == 0: size -= 1
                    memo[leftchr] += 1
                ukl += 1
        
        if ans[1] == sys.maxsize: return ''
        return s[ans[0]:ans[1]+1]


print(Solution.minWindow(Solution, s = "ADOBECODEBANC", t = "ABC"))