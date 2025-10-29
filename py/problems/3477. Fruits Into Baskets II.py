from typing import List

class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        for fruit in fruits:
            for basket in baskets:
                if basket >= fruit:
                    baskets.remove(basket); break
        
        return len(baskets)


s = Solution; fruits = [4,2,5]; baskets = [3,5,4]
print(s.numOfUnplacedFruits(s, fruits, baskets))