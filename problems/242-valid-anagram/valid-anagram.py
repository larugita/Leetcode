class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        seen1 = {}
        seen2 = {}

        for i in range(len(s)):
            if s[i] not in seen1:
                seen1[s[i]] = 1
            else:
                seen1[s[i]] += 1
            if t[i] not in seen2:
                seen2[t[i]] = 1
            else:
                seen2[t[i]] += 1
        for key in seen1:
            if key not in seen2 or seen1[key] != seen2[key]:
                return False
        return True