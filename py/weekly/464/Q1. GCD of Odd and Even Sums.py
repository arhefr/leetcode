class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        oddnums = evennums = 0
        for i in range(1, n+1):
            oddnums += (2*i - 1)
            evennums += (2*i)
        
        for i in range(min(oddnums, evennums)//2, 0, -1):
            if oddnums%i==evennums%i==0: return i
        return 1
print(Solution.gcdOfOddEvenSums(Solution, 4))