class Solution:
    def sortColors(self, nums: List[int]) -> None:
        # [0, 1, 0, 0, 2, 0, 1]
        # [0, 0, 0, 0, 1, 1, 2]
        # [0, 1, 2, 0, 2, 0, 1]
        # [(0), 1, 2, 0, 2, 0, <1>]
        left = 0
        i = 0
        right = len(nums) -1
        while i <= right:
            if nums[i] == 0:
                nums[i], nums[left] = nums[left], nums[i]
                left += 1
            if nums[i] == 2:
                nums[i], nums[right] = nums[right], nums[i]
                right -= 1
            else:
                i += 1
            


        
        



