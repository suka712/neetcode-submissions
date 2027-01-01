class Solution:
    def reverseString(self, s: List[str]) -> None:
        right = len(s) - 1
        for left in range(len(s) // 2):
            # fuck
            s[left], s[-left - 1] = s[-left - 1], s[left]
            

        