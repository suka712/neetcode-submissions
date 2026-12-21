class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        maxCount = 0
        maxLen = 0
        left = 0

        for right in range(len(s)):
            # updates count of char
            count[s[right]] = count.get(s[right], 0) + 1
            # update highest/max count for every char
            maxCount = max(maxCount, count[s[right]])

            # find window length
            winLen = right - left + 1
            # max count of an element within a window.
            # this means we need more replacement to reduce  that count than we have
            if winLen - maxCount > k:
                count[s[left]] = count[s[left]] - 1
                left += 1
                # shrinks both count of left el and windows
            # update max len of highest or lowest
            maxLen = max(maxLen, right - left + 1)

        return maxLen
