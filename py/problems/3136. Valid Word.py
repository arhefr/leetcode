class Solution:
    def isValid(self, word: str) -> bool:
        if len(word) < 3:
            return False

        consonant = False; vowel = False
        for c in word.lower():
            if ord('a') <= ord(c) <= ord('z'):
                if c.lower() in ['a', 'e', 'i', 'o', 'u']:
                    vowel = True
                else:
                    consonant = True
            elif not(ord('0') <= ord(c) <= ord('9')):
                return False
        
        return vowel and consonant

s = Solution; print(s.isValid(s, 'UuE6'))