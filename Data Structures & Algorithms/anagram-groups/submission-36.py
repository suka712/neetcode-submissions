from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}

        for s in strs:
            st = "".join(sorted(s))
            if st not in d:
                d[st] = []
            d[st].append(s)
        return list(d.values())
        