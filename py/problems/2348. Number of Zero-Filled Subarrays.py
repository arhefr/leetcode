from typing import List

class Solution:
    def zeroFilledSubarray(self, nums: List[int]) -> int:
        ans = 0

        buffer = 0
        for num in nums: 
            if num == 0: buffer += 1
            else:
                ans += buffer*((1+buffer)/2)
                buffer = 0

        return int(ans+buffer*((1+buffer)/2))

print(Solution.zeroFilledSubarray(Solution, [0, 0, 1, 0]))
