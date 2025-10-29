from typing import List

class Solution:
    def reverseSubmatrix(self, grid: List[List[int]], x: int, y: int, k: int) -> List[List[int]]:
        for i in range(k//2):
            top = x+i; bottom = x+k-1 - i
            grid[top][y:y+k], grid[bottom][y:y+k] = (grid[bottom][y:y+k], grid[top][y:y+k])
        return grid
print(Solution.reverseSubmatrix(Solution, grid = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]], x = 1, y = 0, k = 3))