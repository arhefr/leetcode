from typing import List

class MySolution:
    def minSwapsCouples(self, row: List[int]) -> bool:
        couples = [[row[i-1], row[i]] for i in range(1, len(row), 2)]; cnt = 0

        maxpeople = [i for i in range(2*len(couples)-1, 0, -2)]
        newcouples = []
        for couple in couples:
            if abs(couple[0]-couple[1]) != 1 or max(couple)%2==0:
                newcouples.append(couple)
            else:
                for people in couple:
                    if people in maxpeople:
                        maxpeople.remove(people)
                        break
        couples = newcouples
        while True:
            
            
            print(couples, maxpeople, cnt)
            a = []; b = []
            for couple in couples:
                for people in couple:
                    if people == maxpeople[0]:
                        a = couple
                    elif people == maxpeople[0]-1:
                        b = couple
            if b != []: couples.remove(b)
            if a != []: couples.remove(a)
            if a != [] and b != []:
                newcouple = [sum(b)-(maxpeople[0]-1), sum(a)-(maxpeople[0])]
                if abs(newcouple[0]-newcouple[1]) == 1 and max(newcouple)%2!=0: couples.append(newcouple)
                cnt+=1; maxpeople.remove(max(a))
            if len(couples) <= 1:
                break
        return cnt
    
# Python
class Solution:
    def minSwapsCouples(self, row: List[int]) -> int:
        swaps = 0
        n = len(row)
        position = [0] * n

        # Map each person to their seat index
        for i in range(n):
            position[row[i]] = i
        print(position)

        # Process pairs of seats
        for i in range(0, n, 2):
            first = row[i]
            second = row[i + 1]
            expected_second = first ^ 1  # Partner of first person
            if second != expected_second:
                swaps += 1
                partner_index = position[expected_second]

                # Swap second person with the correct partner
                row[i + 1], row[partner_index] = row[partner_index], row[i + 1]

                # Update position map after swap
                position[second] = partner_index
                position[expected_second] = i + 1

        return swaps

s = Solution; row = [3,2,0,1]
print(s.minSwapsCouples(s, row))

print(2 ^ 2)