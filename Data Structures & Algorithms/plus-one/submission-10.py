class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # list of strings
        num = int("".join([str(digit) for digit in digits]))
        num = str(num + 1)
        num = list(num)

        return num