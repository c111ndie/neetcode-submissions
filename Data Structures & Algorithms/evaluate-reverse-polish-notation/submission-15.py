class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        to_be_calc = []
        for t in tokens:
            if t in ('+', '-', '*', '/'):
                b = to_be_calc.pop()
                a = to_be_calc.pop()
                if t == '+':
                    to_be_calc.append(a+b)
                elif t == '-':
                    to_be_calc.append(a-b)
                elif t == '*':
                    to_be_calc.append(a*b)
                elif t == '/':
                    to_be_calc.append(int(a/b))
            else:
                to_be_calc.append(int(t))
        return to_be_calc[-1]