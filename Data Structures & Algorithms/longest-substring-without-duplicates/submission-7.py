class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        longest = 0

        left = 0
        for right in range(len(s)):
            if s[right] not in char_set:
                char_set.add(s[right])
                longest = max(longest, len(char_set))
            else:
                # drops til valid
                while s[right] in char_set:
                    char_set.remove(s[left])
                    left += 1
                char_set.add(s[right])
                longest = max(longest, len(char_set))
        return longest


