class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            # ---4#some---3#hot---
            res.append(f"{len(s)}#{s}")
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            # 1. find the delim
            j = i
            while s[j] != "#":
                j += 1
            # extract num of char
            # j is the delim
            length = int(s[i:j])

            # 2. extract char
            start = j + 1
            end = start + length 
            res.append(s[start:end])

            i = end

        return res

            