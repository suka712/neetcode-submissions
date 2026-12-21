class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = "".join(char for char in s if char.isalnum())
        left = 0
        right = len(s) - 1
        while left < right:
            # walks left forward {}
            # fuuf!
            if s[right] != s[left]:
                return False
            left = left + 1
            right = right - 1
            
        return True
            
        
                






        

