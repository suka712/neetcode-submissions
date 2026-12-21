class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1: return False
        op = {
            "]":"[",
            "}":"{",
            ")":"(",
        }
        opens = set(["[", "{", "("])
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
            if bracket in opens: # is an open
                stack.append(bracket)
            else: # is a closing
                if stack:
                    popped = stack.pop()
                    if popped != op[bracket]:
                        return False
                else:
                    return False
        if len(stack) > 0:
            return False
        return True
        
            
