class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set([])
        while True:
            n = sum(int(d) ** 2 for d in str(abs(n)))
            if n == 1:
                return True
            if n not in seen:
                seen.add(n)
            else:
                return False