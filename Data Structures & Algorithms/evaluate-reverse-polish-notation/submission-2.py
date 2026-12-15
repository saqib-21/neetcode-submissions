# Approach: Stack (Reverse Polish Notation)
#
# 1. Iterate through each token in the input.
# 2. If the token is a number, convert it to an integer and push it onto the stack.
# 3. If the token is an operator, pop the two operands from the stack.
# 4. Use a temporary stack to reverse the operands into the correct order.
# 5. Perform the corresponding mathematical operation.
# 6. Push the result back onto the main stack.
# 7. Return the final value remaining in the stack.
#
# Time Complexity: O(n) - Iterate through each token once.
# Space Complexity: O(n) - Stack can hold up to n elements.

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s = []
        result = None

        # Iterate through every token
        for i in range(len(tokens)):

            # If the token is a number, push it onto the stack
            if tokens[i] not in ["+", "-", "*", "/"]:
                s.append(int(tokens[i]))

            else:
                # Create a temporary stack to reverse operand order
                t = []

                #fyi i could also jsut popped second = s.pop and then first =s.pop
                # Pop the two operands from the main stack
                t.append(s.pop())
                t.append(s.pop())

                # Retrieve operands in the correct order
                first = int(t.pop())  # Left operand
                operator = tokens[i]
                second = int(t.pop())  # Right operand

                # Perform the corresponding operation
                if operator == "+":
                    result = first + second
                elif operator == "-":
                    result = first - second
                elif operator == "*":
                    result = first * second
                elif operator == "/":
                    result = int(first / second)  # Truncate toward zero

                # Push the calculated result back onto the stack
                s.append(result)

        # Return the final result
        return s[0]