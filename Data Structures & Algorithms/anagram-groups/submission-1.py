class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        words = {}
        for s in strs:
            key = 0
            for char in s:
                index = ord(char) - ord('a')
                key += 13 ** index
            words.setdefault(key, []).append(s)
        
        return list(words.values())
        