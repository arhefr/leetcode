class Solution:
    def intToRoman(self, num: int) -> str:
        rim = {0: "I",
               1: "V",
               2: "X",
               4: "L",
               5: "C",
               6: "D",
               7: "M"}
        
        i = 0; ans = ''
        while (num//(int('1'+'0'*i))) != 0:
            ans += (num//(int('1'+'0'*i)))%10
            i += 1
        print(ans)

print(Solution.intToRoman(Solution, 39870))