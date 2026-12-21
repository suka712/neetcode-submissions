class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # [1L, 3, 5, 7, 8, 12, 22R]
        # [1L, 3, 5M] 8 [7, 8, 12, 22R]
        # [5]
        left = 0
        right = len(nums) - 1
        
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif target > nums[mid]:
                left = mid + 1
            elif target < nums[mid]:
                right = mid - 1
        return -1