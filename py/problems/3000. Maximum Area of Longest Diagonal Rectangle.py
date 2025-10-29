from typing import List
from math import sqrt


class Solution:
    def areaOfMaxDiagonal(self, dimensions: List[List[int]]) -> int:
        maxelem = [0, 0, 0]
        for length, width in dimensions:
            diag = length*length+width*width
            if (diag > maxelem[2]) or (diag == maxelem[2] and length*width > maxelem[0]*maxelem[1]): maxelem = [length, width, diag]

        return maxelem[0]*maxelem[1]