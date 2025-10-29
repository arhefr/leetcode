class Solution:
    def maxBottlesDrunk(self, numBottles: int, numExchange: int) -> int:
        empty = numBottles; drink = numBottles
        while empty>=numExchange:
            empty -= numExchange
            numExchange += 1; drink += 1; empty += 1
        return drink

print(Solution.maxBottlesDrunk(Solution, 13, 6))