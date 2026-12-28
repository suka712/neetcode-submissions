class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # max_area = 0
        # right = len(heights) - 1
        # for left in range(len(heights)):
        #     cont_height = min(heights[left], heights[right])
        #     max_area = max(max_area, cont_height * (right - left))

    

        # return max_area

        max_a = 0
        left = 0
        right = len(heights) - 1
        while left < right:
            max_a = max(max_a, min(heights[left], heights[right]) * (right - left))
            if heights[left] < heights[right]:
                left += 1
            elif heights[left] > heights[right]:
                right -= 1
            else:
                left += 1

        return max_a