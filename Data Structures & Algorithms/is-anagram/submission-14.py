class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        c1, c2 = {}, {}

        if len(s) != len(t):
            return False
        
        for i in s:
            c1[i] = 1 + c1.get(i, 0)
        
        for j in t:
            c2[j] = 1 + c2.get(j, 0)
        
        return c1 == c2