class Solution:
    def isPalindrome(self, s: str) -> bool:
        # c = "".join(char for char in s if char.isalpha())
        # c = c.lower()
        c = "".join(l for l in s if l.isalnum())
        c = c.lower()
        if c == c[::-1]:
            return True
        return False

        

