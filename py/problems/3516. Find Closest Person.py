class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:
        dx, dy = abs(z-x), abs(z-y)

        if dx < dy: return 1
        elif dx > dy: return 2
        else: return 0