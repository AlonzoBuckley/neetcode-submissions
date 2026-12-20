class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_map = {}
        t_map = {}

        for char in range(len(s)):
            s_map[s[char]] = s_map.get(s[char], 0) + 1
            t_map[t[char]] = t_map.get(t[char], 0) + 1
        for char in s_map:
            if s_map[char] != t_map.get(char, 0):
                return False
        
        return True
        