class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        # 4#word3#hey
        for s in strs:
            res.append(str(len(s)) + "<" + s)

        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "<":
                j += 1
            length = int(s[i:j])
            
            start = j + 1
            end = start + length
            res.append(s[start:end])

            i = end
        
        return res
            # 1. find the delim
            # j = i
            # while s[j] != "#":
            #     j += 1
            # extract num of char
            # j is the delim
            # length = int(s[i:j])

            # # 2. extract char
            # start = j + 1
            # end = start + length 
            # res.append(s[start:end])

            # i = end

            