from typing import List
import heapq

class Solution:
    def maxAverageRatio(self, classes: List[List[int]], extraStudents: int) -> float:

        classes = [[(done/total)-(done+1)/(total+1), done, total] for done, total in classes]
        heapq.heapify(classes)

        while extraStudents:
            _, done, total = heapq.heappop(classes)
            heapq.heappush(classes, [(done+1)/(total+1)-(done+2)/(total+2), done+1, total+1])
            extraStudents-=1
        return sum([done/total for _, done, total in classes])/len(classes)
print(Solution.maxAverageRatio(Solution, classes = [[2,4],[3,9],[4,5],[2,10]], extraStudents = 4))