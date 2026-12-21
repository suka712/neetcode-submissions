class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        rs = "".join(sorted(s))
        rt = "".join(sorted(t))
        if rs == rt:
            return True
        return False