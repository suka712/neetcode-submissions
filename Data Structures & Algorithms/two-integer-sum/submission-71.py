class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = { num: i for i, num in enumerate(nums)}
        for i, num in enumerate(nums):
            if target - num in d and d[target - num] != i:
                return [i, d[target - nums[i]]]
