class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        res = {}
        for num in nums:
            if num not in res:
                res[num] = 1
            else:
                res[num] += 1
        for num, count in res.items():
            if count > 1:
                return True
        return False