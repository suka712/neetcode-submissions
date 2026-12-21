class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # list of strings
        num = list(str((int("".join([str(digit) for digit in digits]))) + 1))

        return num