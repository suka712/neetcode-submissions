from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        has = set(s1)
        found = set()
        sig = collections.Counter(s1)
        win = collections.Counter()

        left = 0
        if len(s2) < len(s1):
            return False

        for right in range(len(s2)):
            # found a unique one
            if s2[right] in sig:
                win[s2[right]] += 1
            # if winlen exceeds, shrink
            if right - left + 1 > len(s1):
                if s2[left] in sig:
                    win[s2[left]] -= 1
                left += 1
            
            # check
            if win == sig:
                return True

        return False