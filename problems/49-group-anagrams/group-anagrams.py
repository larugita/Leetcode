class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res = {}
        for word in strs:
            count = [0]*26
            for char in word:
                count[ord(char) - ord("a")] += 1
            count = tuple(count)
            if count not in res:
                res[count] = [word]
            else:
                res[count].append(word)
        return list(res.values())