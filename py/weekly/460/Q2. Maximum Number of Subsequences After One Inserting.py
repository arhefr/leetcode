# class Solution:
#     def numOfSubsequences(self, s: str) -> int:
#         s = ''.join([chr for chr in s if chr in 'LCT']);
#         while len(s) != 0 and s[0] not in  'LC':
#             s = s[1:]
#         if len(set(s)) <= 1: return 0
#         n = len(s)
        
#         ans = 0; L = 0;
#         if s.count('T') >= 1 and s.count('C') >= 1: s = 'L'+s
#         elif s.count('T') == 0: s += 'T'
#         elif s.count('C') == 0:
#             t = n-s[::-1].index('T')-1
#             s = s[:t]+'C'+s[t:]
#         n += 1
#         T = [int(s[n-1]=='T')]*n
#         for i in range(n-2, -1, -1): T[i] = T[i+1] + int(s[i] == 'T')
#         for idx, chr in enumerate(s):
#             if chr == 'L': L += 1
#             elif chr == 'C': ans += L*T[idx]

class Solution:
    def numOfSubsequences(self, s: str) -> int:
        s = ''.join([chr for chr in s if chr in 'LCT']); n = len(s)
        if len(set(s)) <= 1: return 0

        T = [int(s[n-1]=='T')]*n
        for i in range(n-2, -1, -1): T[i] = T[i+1] + int(s[i] == 'T')
        
        bonusL = bonusT = 0
        ans = 0; L = 0

        for idx, chr in enumerate(s):
            if chr == 'L': L += 1
            elif chr == 'C':
                bonusL += (L+1)*T[idx]
                bonusT += L*(T[idx]+1)
                ans += L*T[idx]

        return max(bonusT, bonusL, max([ans+s[:i].count('L')*T[i] for i in range(n-1, -1, -1)]))
print(Solution.numOfSubsequences(Solution, s = "TTCCLLLTTC"))