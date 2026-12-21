class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # map num: i
        nm = { num: i for i, num in enumerate(nums) }
        # loop to find the other
        for i in range(len(nums)):
            if target - nums[i] in nm and i != nm[target - nums[i]]:
                return [i, nm[target - nums[i]]]
