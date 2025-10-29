from typing import List

class Solution:
    def largestTriangleArea(self, points: List[List[int]]) -> float:
        n = len(points); maxarea = 0
        points.sort(key=lambda point: point[1]); points.sort(key=lambda point: point[0])
        for i in range(n):
            for j in range(i, n):
                for k in range(j, n):
                    if not(i != j != k): continue
                    x1, y1, x2, y2, x3, y3 = points[i][0], points[i][1], points[j][0], points[j][1], points[k][0], points[k][1]
                    area = 0.5 * abs(x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2))
                    maxarea = max(maxarea, area)
        
        return maxarea

