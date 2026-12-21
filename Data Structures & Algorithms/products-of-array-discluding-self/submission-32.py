class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left = [0] * n
        right = [0] * n
        lv = 1
        rv = 1

        j = len(nums) - 1
        for i, num in enumerate(nums):
            left[i] = lv
            right[j] = rv
            lv *= nums[i]
            rv *= nums[j]
            j -= 1

        return [l * r for l, r in zip(left, right)]