class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for i in range(len(tokens)):
            if tokens[i] == "+":
                a= stack.pop()
                b= stack.pop()
                stack.append(a + b)
            elif tokens[i] == "*":
                a= stack.pop()
                b= stack.pop()
                stack.append(a * b)
            elif tokens[i] == "-":
                b= stack.pop()
                a= stack.pop()
                stack.append(a - b)
            elif tokens[i] == "/":
                b= stack.pop()
                a= stack.pop()
                stack.append(int(a/b))
            else:
                stack.append(int(tokens[i]))
        return stack[-1]
