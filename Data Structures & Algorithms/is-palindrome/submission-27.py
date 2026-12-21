class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        c = "".join(l for l in s if l.isalnum())
        if c == c[::-1]:
            return True
        return False

        

