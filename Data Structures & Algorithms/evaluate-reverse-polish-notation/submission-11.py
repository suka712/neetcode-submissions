class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        vals = []
        holding = 0
        ops = {"+", "-", "*", "/"}


        # for each token, hold a list of values []
        # [1, 2, +, 4, 5]
        # adds 1, 2 to the token
        # third element is an operator, we evaluate the res, popping the two and adding result back in.
        # [1, 2] [3]
        # adds next element
        # third token is where we perform operation again
        # last token should be a notation
        for token in tokens:
            if token not in ops:
                vals.append(int(token))
            else:
                first = vals.pop()
                second = vals.pop()
                res = 0
                if token == "+":
                    res = first + second
                elif token == "-":
                    res = second - first
                elif token == "*":
                    res = first * second
                elif token == "/":
                    res = int(second / first)
                vals.append(res)

        return vals[0]