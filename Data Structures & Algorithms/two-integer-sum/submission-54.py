class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nm = { num: i for i, num in enumerate(nums) }
        # maps val:i 
        for i, num in enumerate(nums):
            # complement exists and complement index is not cur index
            if (target - num in nm and nm.get(target - num) != i):
                return [i, nm.get(target - num)]
                # return [nm.get(target - num), i]