class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        ops = ['+', '-', '/', '*']
        for t in tokens:
            if t in ops:
                num1 = stack.pop()
                num2 = stack.pop()
                res = (
                        int(num1) + int(num2) if t == '+' else
                        int(num2) - int(num1) if t == '-' else
                        int(num2) / int(num1) if t == '/' else
                        int(num1) * int(num2)
                    )
                stack.append(res)
            else:
                stack.append(t)
        return int(stack.pop())

        