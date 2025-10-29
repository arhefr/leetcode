from typing import List

class Solution:
    def countHillValley(self, nums: List[int]) -> int:
        cnt = 0; idx = 1
        while idx != len(nums)-1:
            num = nums[idx]

            if num == nums[idx+1]: 
                nums.pop(idx+1); continue
            
            if idx != len(nums) and num != nums[idx-1] and (num-nums[idx-1])*(num-nums[idx+1])>0:
                cnt += 1
            
            idx += 1
        return cnt

s = Solution; nums = [6,6,5,5,4,1]
print('\n', s.countHillValley(s, nums))