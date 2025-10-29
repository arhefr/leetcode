class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        empty = numBottles; fill = numBottles
        while empty//numExchange > 0:
            fill += empty//numExchange
            empty = empty//numExchange + empty%numExchange
        return fill
print(Solution.numWaterBottles(Solution, 15, 4))