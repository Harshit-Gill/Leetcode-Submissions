class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = {}
        for i, x in enumerate(nums):
            if x in seen:
                return True
            seen[x] = i
        return False
            
