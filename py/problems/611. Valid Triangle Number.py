from typing import List
class Solution:
    def triangleNumber(self, nums: List[int]) -> int:
        nums.sort(); n = len(nums); ans = 0

        for i in range(n-1, -1, -1):
            ukl, ukr = 0, i-1

            while ukl < ukr:
                if nums[ukl]+nums[ukr] > nums[i]: ans += ukr-ukl; ukr -= 1
                else: ukl += 1

        return ans
print(Solution.triangleNumber(Solution, nums=[2, 3, 4, 4]))