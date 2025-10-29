class Solution(object):
    def maxSum(self, nums):
        numspos = [num for num in nums if num > 0]
        if len(numspos) == 0: return max(nums)
        return sum(set(numspos))

class Solution(object):
    def maxSum(self, nums):
        sum = 0
        for num in set(nums):
            if num > 0: sum += num
        if sum == 0: return max(nums)
        return sum

s = Solution; nums = [-17, -15, 19]
print(s.maxSum(s, nums))