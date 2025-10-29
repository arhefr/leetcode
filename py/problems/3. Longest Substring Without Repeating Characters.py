class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        memo = {s[0]}; ukl = 0; ans = 0

        for ukr, chr in enumerate(s[1:], 1):
            
            while chr in memo:
                memo.remove(s[ukl]); ukl += 1

            memo.add(chr); ans = max(ans, ukr-ukl+1)
        return ans
print(Solution.lengthOfLongestSubstring(Solution, 'abcddsda'))