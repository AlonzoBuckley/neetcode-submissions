class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_map = {}
        t_map = {}
        
        for c in range(len(t)):
            s_map[s[c]] = s_map.get(s[c], 0) + 1
            t_map[t[c]] = t_map.get(t[c], 0) + 1

        for c in t_map:
            if t_map[c] != s_map.get(c, 0):
                return False
        return True        