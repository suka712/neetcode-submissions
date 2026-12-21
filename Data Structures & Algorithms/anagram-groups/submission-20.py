class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        wd = {}


        for word in strs:
            key = "".join(sorted(word))
            if key not in wd:
                wd[key] = []
            wd[key].append(word)

        return list(wd.values())