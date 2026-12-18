class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        letter1 = {}
        letter2 = {}

        for char in s:
            if char not in letter1:
                letter1[char] = 1
            letter1[char] += 1
        
        for char in t:
            if char not in letter2:
                letter2[char] = 1
            letter2[char] += 1
        
        return letter1 == letter2