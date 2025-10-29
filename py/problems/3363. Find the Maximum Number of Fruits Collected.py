from typing import List
from time import time


class Solution:
    def maxCollectedFruits(self, fruits: List[List[int]]) -> int:
        n = len(fruits); diagonal = sum([fruits[x][x] for x in range(n)])
        
        for i in range(n): fruits[i].append(0)
        fruits.append([0]*(n+1))

        for i in range(n//2):
            for j in range(i+1, n):
                if i == n-j-1: break
                fruits[i][j] = 0

        for j in range(n//2):
            for i in range(j+1, n):
                if i == n-j-1: break
                fruits[i][j] = 0

        for i in range(1, n-1):
            j = n-1
            while i != j:
                fruits[i][j] += max(fruits[i-1][j+1], fruits[i-1][j], fruits[i-1][j-1])
                j -= 1
        
        for j in range(1, n-1):
            i = n-1
            while i != j:
                fruits[i][j] += max(fruits[i-1][j-1], fruits[i+1][j-1], fruits[i][j-1])
                i -= 1

        return diagonal+fruits[n-1][n-2]+fruits[n-2][n-1]
        

start = time()
s = Solution; fruits = [[16,   3,    11,   14],
                        [3,    0,    10,   13],
                        [7,    18,   8,    7 ],
                        [7,    8,    5,    7 ],]; print(s.maxCollectedFruits(s, fruits)); print(time()-start)