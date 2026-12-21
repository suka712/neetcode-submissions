class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # [7,6,6,7,8]
        # [6,6,7,7,8] sorted
        # [5,6,6,7,7] for example
        # would have 5 as stand out
        if len(nums) == 1:
            return nums[0]
        nums = sorted(nums)
        if nums[0] and nums[0] != nums[1]:
            return nums[0]
        # [1,1,2,2,3,3,4]
        # all comes in pair plus left out
        # len is odd always
        if nums[len(nums) - 1] != nums[len(nums) - 2]:
            return nums[len(nums) - 1]
        # [5,5,6,7,7]
        # slide every 2 nums
        for i in range(0, len(nums) - 1, 2):
            if nums[i] != nums[i + 1]:
                return nums[i]


            
