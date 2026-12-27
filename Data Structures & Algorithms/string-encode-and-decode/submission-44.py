class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []

        for s in strs:
            # 4$word
            res.append(str(len(s)) + "x" + s)
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []

        # if len(s) == 0:
        #     return []

        left = 0
        right = 0
        # 2$hi
        while right < len(s):
            while s[right] != "x":
                right += 1
            length = int(s[left:right])
            word = s[right + 1:right + length + 1]
            res.append(word)
            left = right = right + length + 1
            
        return res

    