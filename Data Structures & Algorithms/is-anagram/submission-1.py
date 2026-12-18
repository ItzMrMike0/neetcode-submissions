class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        letter1 = {}
        letter2 = {}

        for i in range(len(s)):
            letter1[s[i]] = 1 + letter1.get(s[i], 0)
            letter2[t[i]] = 1 + letter2.get(t[i], 0)
        
        return letter1 == letter2