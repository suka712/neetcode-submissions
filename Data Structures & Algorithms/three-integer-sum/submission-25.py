class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        piv = 0
        for piv in range(len(nums)):
            if piv > 0 and nums[piv] == nums[piv - 1]:
                continue
            left = piv + 1
            right = len(nums) - 1
            while left < right:
                if nums[left] + nums[right] + nums[piv] < 0:
                    left += 1
                elif nums[left] + nums[right] + nums[piv] > 0:
                    right -= 1
                else:
                    res.append([nums[piv], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

        return res