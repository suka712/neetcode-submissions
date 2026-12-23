class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        lmax = rmax = 0
        total = 0

        while left < right:
            if height[left] < height[right]:
                lmax = max(lmax, height[left])
                total += lmax - height[left]
                left += 1
            else:
                rmax = max(rmax, height[right])
                total += rmax - height[right]
                right -= 1
        return total
