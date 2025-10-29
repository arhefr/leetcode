from collections import defaultdict

class Solution:
    def maxFreqSum(self, s: str) -> int:
        freq = defaultdict(int)

        for chr in s:
            freq[chr] += 1

        maxVow = maxCon = 0
        for key, item in freq.items():
            if key in 'aeiou': maxVow = max(maxVow, item)
            else: maxCon = max(maxCon, item)
        
        return maxCon+maxVow
print(Solution.maxFreqSum(Solution, "aboba"))
