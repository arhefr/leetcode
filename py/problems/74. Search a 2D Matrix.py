from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix[0]); l = 0; r = len(matrix)*m
        while l != r:
            mid = (l + r) // 2; elem = matrix[mid//m][mid - m*(mid//m)]
            if elem == target: return True
            if target > elem: l = mid+1
            else: r = mid
        return False

s = Solution; matrix = [[1],[3]]; target = 1; print(s.searchMatrix(s, matrix, target))