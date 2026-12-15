class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s = []
        result = None

        for i in range(len(tokens)):
            if tokens[i] not in ["+", "-", "*", "/"]:
                s.append(int(tokens[i]))

            else:
                t = []

                t.append(s.pop())
                t.append(s.pop())

                first = int(t.pop())
                operator = tokens[i]
                second = int(t.pop())

                if operator == "+":
                    result = first + second
                elif operator == "-":
                    result = first - second
                elif operator == "*":
                    result = first * second
                elif operator == "/":
                    result = int(first / second)
                print(result)
                s.append(result)
        return s[0]