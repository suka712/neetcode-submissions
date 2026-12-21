class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prod_left = [0] * n
        prod_right = [0] * n
        lv = 1
        rv = 1

        j = len(nums) - 1
        for i, num in enumerate(nums):
            prod_left[i] = lv
            prod_right[j] = rv
            lv *= nums[i]
            rv *= nums[j]
            j -= 1

        return [a * b for a, b in zip(prod_left, prod_right)]
