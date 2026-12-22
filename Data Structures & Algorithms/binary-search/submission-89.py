class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # [2L, 3, 5M, 6, 12, 15R]
        # [5LR]
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif target < nums[mid]:
                right = mid - 1
            elif target > nums[mid]:
                left = mid + 1
        return -1