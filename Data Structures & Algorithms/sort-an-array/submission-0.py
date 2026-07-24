import random
from typing import List

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def quicksort(low: int, high: int):
            if low >= high: return
            
            # Clean randomized pivot swap
            r = random.randint(low, high)
            nums[r], nums[high] = nums[high], nums[r]
            
            # Simple, readable Lomuto partition loop
            pivot = nums[high]
            i = low
            for j in range(low, high):
                if nums[j] < pivot:  # Strict less-than keeps it stable
                    nums[i], nums[j] = nums[j], nums[i]
                    i += 1
            
            nums[i], nums[high] = nums[high], nums[i]
            
            # Recurse
            quicksort(low, i - 1)
            quicksort(i + 1, high)

        quicksort(0, len(nums) - 1)
        return nums