class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        need = {}

        for char in s1:
            need[char] = need.get(char, 0) + 1

        left = 0

        for right, char in enumerate(s2):
            need[char] = need.get(char, 0) - 1

            while need[char] < 0:
                need[s2[left]] += 1
                left += 1
            
            if right - left + 1 == len(s1):
                return True
        
        return False