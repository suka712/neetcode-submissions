class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        left = n - 1
        right = m - 1
        piv = n + m - 1
        
        while left >= 0:
            if right >= 0 and nums1[right] > nums2[left]:
                nums1[piv] = nums1[right]
                right -= 1
            else:
                nums1[piv] = nums2[left]
                left -= 1
            piv -= 1



            