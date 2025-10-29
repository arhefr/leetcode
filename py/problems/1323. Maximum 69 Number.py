class Solution:
    def maximum69Number (self, num: int) -> int:
        res = str(num)
        for idx in range(len(res)):
            if res[idx] == '6': return res[:idx]+'9'+res[idx+1:]
        return res
print(bin(6699)[2:])
print(bin(9699)[2:])
print(Solution.maximum69Number(Solution, '9699'))