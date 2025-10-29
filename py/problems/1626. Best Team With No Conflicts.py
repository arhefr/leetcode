from typing import List

# class Solution:
#     def bestTeamScore(self, scores: List[int], ages: List[int]) -> int:
#         n = len(scores); players = sorted(sorted(zip(ages, scores), key = lambda x: x[1]), key = lambda x: x[0])
#         dp = [0]*n
#         for i in range(n):
#             dp[i] = players[i][1]
#             for j in range(i):
#                 if players[j][1] <= players[i][1]: dp[i] = max(dp[i], dp[j]+players[i][1])
#         return max(dp)

class Solution:
    def bestTeamScore(self, scores: List[int], ages: List[int]) -> int:
        max_sum = [0] * (max(ages)+1)

        print(sorted(zip(scores, ages)))
        for score, age in sorted(zip(scores, ages)):
            max_sum[age] = max(max_sum[:age+1]) + score
            print(max_sum)
        return max(max_sum)
 
print(Solution.bestTeamScore(Solution, scores = [1,3,5,10,15], ages = [1,2,3,4,5]))