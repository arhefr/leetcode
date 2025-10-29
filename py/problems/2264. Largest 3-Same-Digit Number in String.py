class Solution:
    def largestGoodInteger(self, num: str) -> str:
        
        buffer = ''; ans = -1
        for chr in num:
            if buffer == '' or chr in buffer:
                buffer += chr
                if len(buffer) == 3: ans = max(ans, int(buffer)); buffer = ''
            else: buffer = ''
        if ans == 0: return '000'
        return ans