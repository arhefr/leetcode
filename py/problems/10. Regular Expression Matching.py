from typing import List

# class Solution:
    
#     def isMatch(self, s: str, p: str) -> bool:
#         def f(s: str, tasks: List[int]) -> bool:
#             for t, task in enumerate(tasks): 
#                 if s == '':
#                     if all([len(tasks[x])==2 for x in range(t, len(tasks))]): return True
#                     return False

#                 if len(task) == 1:
#                     if s[0] == task[0] or task[0] == '.': s = s[1:]
#                     else: return False

#                 else:
#                     for i in range(len(s)):
#                         chr = s[i]
#                         if chr == task[0][0] or task[0][0] == '.':
#                             if i == 0:
#                                 if f(s[i:], tasks[t+1:]): return True
#                             else:
#                                 if f(s[i:], tasks[t+1:]): return True
#                         else:
#                             if f(s[i:], tasks[t+1:]): return True
#                             break

#                     return False

#             if s != '': return False
#             return True
                        

#         tasks = []
#         chr = ''
#         for i in range(len(p)):
#             if chr == '':
#                 if p[i] != '*': chr = p[i]
#                 continue
#             if p[i] != '*':
#                 tasks.append(chr)
#                 chr = p[i]
#             else:
#                 tasks.append(chr+'*')
#                 chr = ''
#         if chr != '':
#             tasks.append(chr)

#         return f(s, tasks)

class Solution(object):
    def isMatch(self, s, p):
        m, n = len(s), len(p)
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True

        for j in range(1, n + 1):
            print(j)
            if p[j - 1] == '*':
                dp[0][j] = dp[0][j - 2]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                print(s[i-1], p[j-1])
                if p[j - 1] in {s[i - 1], '.'}:
                    dp[i][j] = dp[i - 1][j - 1]

                elif p[j - 1] == '*':
                    dp[i][j] = dp[i][j - 2]
                    if p[j - 2] in {s[i - 1], '.'}:
                        dp[i][j] = dp[i][j] or dp[i - 1][j]
                
            for x in dp:
                print(x)
            print()

        return dp[m][n]

solution = Solution; s = "abcd"; p = "abc*d*"
print(solution.isMatch(solution, s, p))