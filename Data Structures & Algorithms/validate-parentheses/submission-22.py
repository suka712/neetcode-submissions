class Solution:
    def isValid(self, s: str) -> bool:
        op = {
            "]":"[",
            "}":"{",
            ")":"(",
            }
        # []
        # [
        # ()[]{}
        # input is [(])
        # [(
        # push opening brackets in
        # if encounters closing, pop
        # if popped is not an opposite, return false
        # every popped should be opening
        # [ 
        stack = []
        for bracket in s:
            # if is opening
            if bracket not in op:
                stack.append(bracket)
            # if is closing
            elif bracket in op:
                # opening
                if len(stack) == 0:
                    return False
                popped = stack.pop()
                if popped != op[bracket]:
                    return False

        if len(stack) != 0:
            return False

        return True