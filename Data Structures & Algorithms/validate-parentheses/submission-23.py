class Solution:
    def isValid(self, s: str) -> bool:
        pair = {
            "]":"[",
            "}":"{",
            ")":"(",
            }

        stack = []
        for bracket in s:
            if bracket not in pair:
                stack.append(bracket)
            elif bracket in pair:
                if len(stack) == 0:
                    return False
                popped = stack.pop()
                if popped != pair[bracket]:
                    return False

        if len(stack) != 0:
            return False

        return True