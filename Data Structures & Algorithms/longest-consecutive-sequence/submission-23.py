class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ns = set(nums)

        longest = 0

        # if nums == []:
        #     return 0

        for n in ns:
            if n - 1 not in ns:
                length = 1
                while n + 1 in ns:
                    length += 1
                    n += 1
                longest = max(longest, length)
                
        return longest


