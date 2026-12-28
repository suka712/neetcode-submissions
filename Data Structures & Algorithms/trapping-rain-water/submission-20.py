class Solution:
    def trap(self, height: List[int]) -> int:
        total = 0
        left = 0
        right = len(height) - 1

        #
        lmax = height[left]
        rmax = height[right]

        # [3, 1, 0, 4]
        while left < right:
            if height[left] <= height[right]:
                left += 1
            elif height[left] > height[right]:
                right -= 1

            lmax = max(lmax, height[left])
            rmax = max(rmax, height[right])
            

            if height[left] < lmax:
                total += lmax - height[left]
            if height[right] < rmax:
                total += rmax - height[right]

                
        return total