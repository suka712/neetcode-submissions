class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        vals = []
        ops = {"+", "-", "*", "/"}


        for token in tokens:
            if token not in ops:
                vals.append(token)
            else:
                first = int(vals.pop())
                second = int(vals.pop())
                if token == "+":
                    vals.append(first + second)
                elif token == "*":
                    vals.append(first * second)
                elif token == "-":
                    vals.append(second - first)
                elif token == "/":
                    vals.append(second / first)
        return int(vals[0])