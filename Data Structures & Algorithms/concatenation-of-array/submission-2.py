class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        new = [1] * len(nums) * 2
        for i in range(len(nums)):
            new[i] = nums[i]
            new[i + len(nums)] = nums[i]
        return new