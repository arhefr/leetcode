from typing import List

class Solution:
    def minimumArea(self, grid: List[List[int]]) -> int:
        a = b = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    a |= (1 << i); b |= (1 << j)

        bina, binb = bin(a)[2:], bin(b)[2:]
        while bina[-1] == '0': bina = bina[:-1]
        while binb[-1] == '0': binb = binb[:-1]

        return len(bina)*len(binb)

print(Solution.minimumArea(Solution, [[1,0,0],
                                      [1,0,0]]))