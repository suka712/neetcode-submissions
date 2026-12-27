class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod_left = [0] * len(nums)
        prod_right = [0] * len(nums)
        right = len(nums) - 1
        # [1, 2, 4, 6] - original
        # [48, 24, 12, 8] - expected
        # at n, previous product times previous num
        # [1, ]
        for left in range(len(nums)):
            if left == 0:
                prod_left[left] = prod_right[right] = 1
            else:
                prod_left[left] = nums[left - 1] * prod_left[left - 1]
                prod_right[right] = nums[right + 1] * prod_right[right + 1]
            right -= 1

        res = [0] * len(nums)
        for left in range(len(nums)):
            res[left] = prod_left[left] * prod_right[left]
        return res