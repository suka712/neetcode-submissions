class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}

        for word in strs:
            ordered = "".join(sorted(word))
            if ordered not in d:
                d[ordered] = []
            d[ordered].append(word)

        return list(d.values())