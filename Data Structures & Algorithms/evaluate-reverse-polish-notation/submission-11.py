class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token == "+":
                a, b = int(stack.pop()), int(stack.pop())
                stack.append(str(a + b))
            elif token == "-":
                a, b = int(stack.pop()), int(stack.pop())
                stack.append(str(b - a))
            elif token == "*":
                a, b = int(stack.pop()), int(stack.pop())
                stack.append(str(a * b))
            elif token == "/":
                a, b = float(stack.pop()), float(stack.pop())
                stack.append(str(int(b / a)))
            else:   
                stack.append(token)
        
        return int(stack[-1])