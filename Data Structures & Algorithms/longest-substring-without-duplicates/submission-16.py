class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        longest = 0
        left = 0
        right = 0
        # walk right and add
        # if found dupe, drop til satisfies
        while right < len(s):
            while s[right] in char_set:
                    char_set.remove(s[left])
                    left += 1

            if s[right] not in char_set:
                char_set.add(s[right])
                
            right += 1
            longest = max(longest, right - left)
        return longest