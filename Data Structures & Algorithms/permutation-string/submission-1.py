class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)

        if n > len(s2):
            return False

        a1 = {}
        a2 = {}

        for char in s1:
            a1[char] = a1.get(char, 0) + 1
        
        for i in range(0, n):
            a2[s2[i]] = a2.get(s2[i], 0) + 1
        
        for i in range (n, len(s2)):
            if a1 == a2:
                return True
            old = s2[i - n]
            a2[s2[i - n]] -= 1
            if a2[old] == 0:
                del a2[old]
            a2[s2[i]] = a2.get(s2[i], 0) + 1


        return a1 == a2