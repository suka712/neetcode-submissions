class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ns = set(nums)
        if len(nums) == len(ns):
            return False
        return True
