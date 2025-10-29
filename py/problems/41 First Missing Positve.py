from typing import List

class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums); arr = [0]*(n+2)
        for num in nums:
            if 1 <= num <= n+1:
                arr[num]= True
                
        for i in range(1, len(arr)):
            print(arr[i])
            if arr[i] == False:
                return i

nums = [1]; s = Solution
print(s.firstMissingPositive(s, nums))