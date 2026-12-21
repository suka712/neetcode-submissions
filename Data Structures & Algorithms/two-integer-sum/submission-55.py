class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # map num: i
        nm = { num: i for i, num in enumerate(nums)}

        for i, num in enumerate(nums):
            # check by key
            if (target - num in nm and nm[target - num] != i):
                return [i, nm[target - num]]
                
